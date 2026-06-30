const request = require('../../utils/request')

Page({
  data: {
    records: [],
    loading: false
  },

  onShow() {
    this.loadRecords()
  },

  goBack() {
    const pages = getCurrentPages()
    if (pages.length > 1) {
      wx.navigateBack()
      return
    }
    wx.redirectTo({
      url: '/pages/profile/profile'
    })
  },

  loadRecords() {
    const token = wx.getStorageSync('token')
    if (!token) {
      wx.showToast({
        title: '请先登录',
        icon: 'none'
      })
      wx.navigateTo({
        url: '/pages/login/login'
      })
      return
    }

    this.setData({
      loading: true
    })

    request({
      url: '/activity/registrations',
      method: 'GET'
    }).then(records => {
      this.setData({
        records: this.formatRecords(records || []),
        loading: false
      })
    }).catch(err => {
      this.setData({
        loading: false
      })
      console.log('获取报名记录失败', err)
    })
  },

  formatRecords(records) {
    return records.map(item => ({
      ...item,
      amountText: Number(item.amount || 0).toFixed(2),
      statusText: item.statusName || (item.status === 1 ? '已报名' : '已取消'),
      createdText: this.formatTime(item.createTime),
      activityDateText: item.activityDateText || ''
    }))
  },

  formatTime(value) {
    if (!value) {
      return ''
    }
    return String(value).replace('T', ' ').slice(0, 16)
  },

  cancelRegistration(e) {
    const activityId = e.currentTarget.dataset.activityId
    if (!activityId) {
      return
    }

    wx.showModal({
      title: '取消报名',
      content: '确定取消这条活动报名吗？',
      confirmText: '取消报名',
      confirmColor: '#ff4d18',
      success: res => {
        if (!res.confirm) {
          return
        }

        request({
          url: '/activity/cancel',
          method: 'POST',
          data: {
            activityId
          }
        }).then(() => {
          wx.showToast({
            title: '已取消报名',
            icon: 'success'
          })
          this.loadRecords()
        }).catch(err => {
          console.log('取消报名失败', err)
        })
      }
    })
  }
})
