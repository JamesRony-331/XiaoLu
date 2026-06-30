const request = require('../../utils/request')

Page({
  data: {
    activityId: '',
    activity: {}
  },

  onLoad(options) {
    const activityId = options.activityId || 'thanks-20260713'
    this.setData({
      activityId
    })
    this.loadActivity(activityId)
  },

  onShow() {
    if (this.data.activityId) {
      this.loadActivity(this.data.activityId)
    }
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
        activity: activity || {}
      })
    }).catch(err => {
      console.log('活动详情加载失败', err)
    })
  },

  goBack() {
    const pages = getCurrentPages()
    if (pages.length > 1) {
      wx.navigateBack()
      return
    }
    wx.redirectTo({
      url: '/pages/activity/activity'
    })
  },

  handleAction() {
    const activity = this.data.activity
    if (activity.canCancel) {
      this.cancelRegistration()
      return
    }
    if (!activity.canRegister) {
      wx.showToast({
        title: activity.buttonText || '暂不可报名',
        icon: 'none'
      })
      return
    }

    const token = wx.getStorageSync('token')
    if (!token) {
      wx.navigateTo({
        url: '/pages/login/login'
      })
      return
    }

    wx.navigateTo({
      url: `/pages/register/register?activityId=${this.data.activityId}`
    })
  },

  cancelRegistration() {
    wx.showModal({
      title: '取消报名',
      content: '确定取消当前活动报名吗？',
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
            activityId: this.data.activityId
          }
        }).then(() => {
          wx.showToast({
            title: '已取消报名',
            icon: 'success'
          })
          this.loadActivity(this.data.activityId)
        }).catch(err => {
          console.log('取消报名失败', err)
        })
      }
    })
  }
})
