const request = require('../../utils/request')

Page({
  data: {
    selectedPaymentIndex: 0,
    payments: [
      { name: '支付宝', icon: '支', color: '#1687ff' },
      { name: '云闪付', icon: '银', color: '#f23b34' },
      { name: '数字人民币', icon: '¥', color: '#e71934' }
    ],
    attendee: {
      name: '李辉宣',
      phone: '14952388250'
    },
    remark: '',
    event: {
      activityId: 'thanks-20260713',
      title: '',
      dateText: '',
      address: '鹿城区会展路1500号富银大楼3F',
      amount: 0,
      priceText: '免费'
    },
    submitting: false
  },

  onLoad(options) {
    const userProfile = wx.getStorageSync('userProfile')
    if (userProfile) {
      this.setData({
        attendee: {
          name: userProfile.name || this.data.attendee.name,
          phone: userProfile.phone || this.data.attendee.phone
        }
      })
    }

    this.loadActivity(options.activityId || this.data.event.activityId)
  },

  loadActivity(activityId) {
    request({
      url: '/activity/detail',
      method: 'GET',
      data: {
        activityId
      }
    }).then(activity => {
      this.setData({
        event: {
          activityId: activity.activityId,
          title: activity.title,
          dateText: activity.dateText,
          address: activity.address,
          amount: activity.amount || 0,
          priceText: activity.priceText
        }
      })
    }).catch(err => {
      console.log('报名活动信息加载失败', err)
    })
  },

  goBack() {
    const pages = getCurrentPages()
    if (pages.length > 1) {
      wx.navigateBack()
      return
    }
    wx.redirectTo({
      url: `/pages/activity-detail/activity-detail?activityId=${this.data.event.activityId}`
    })
  },

  selectPayment(e) {
    this.setData({
      selectedPaymentIndex: Number(e.currentTarget.dataset.index)
    })
  },

  onAttendeeInput(e) {
    const field = e.currentTarget.dataset.field
    this.setData({
      [`attendee.${field}`]: e.detail.value
    })
  },

  onRemarkInput(e) {
    this.setData({
      remark: e.detail.value
    })
  },

  submitRegistration() {
    if (this.data.submitting) {
      return
    }

    const token = wx.getStorageSync('token')
    if (!token) {
      wx.showModal({
        title: '请先登录',
        content: '登录后才能提交活动报名。',
        confirmText: '去登录',
        confirmColor: '#ff4d18',
        success: res => {
          if (res.confirm) {
            wx.navigateTo({
              url: '/pages/login/login'
            })
          }
        }
      })
      return
    }

    const attendeeName = this.data.attendee.name.trim()
    const attendeePhone = this.data.attendee.phone.trim()
    if (!attendeeName || !attendeePhone) {
      wx.showToast({
        title: '请填写姓名和手机号',
        icon: 'none'
      })
      return
    }
    if (!/^1[3-9]\d{9}$/.test(attendeePhone)) {
      wx.showToast({
        title: '请输入11位手机号',
        icon: 'none'
      })
      return
    }

    const payment = this.data.payments[this.data.selectedPaymentIndex]
    const payload = {
      activityId: this.data.event.activityId,
      activityTitle: this.data.event.title,
      attendeeName,
      attendeePhone,
      paymentMethod: payment.name,
      amount: this.data.event.amount,
      remark: this.data.remark.trim()
    }

    this.setData({
      submitting: true
    })

    request({
      url: '/activity/register',
      method: 'POST',
      data: payload
    }).then(() => {
      this.handleSubmitSuccess(payload)
      this.setData({
        submitting: false
      })
    }).catch(err => {
      this.setData({
        submitting: false
      })
      console.log('报名失败', err)
    })
  },

  handleSubmitSuccess() {
    wx.showToast({
      title: '报名提交成功',
      icon: 'success'
    })

    setTimeout(() => {
      wx.redirectTo({
        url: '/pages/index/index'
      })
    }, 700)
  }
})
