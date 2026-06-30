const request = require('../../utils/request')

const guestUser = {
  name: '未登录',
  community: '登录后查看社区信息',
  room: ''
}

Page({
  data: {
    isLoggedIn: false,
    user: guestUser,
    stats: [
      { value: '12', label: '报名活动' },
      { value: '8', label: '参与服务' },
      { value: '36', label: '积分' }
    ],
    tools: [
      { name: '我的钱包', icon: '/assets/profile/icon-wallet.png' },
      { name: '服务统计', icon: '/assets/profile/icon-pie.png' },
      { name: '社区共建', icon: '/assets/profile/icon-handshake.png' },
      { name: '收藏活动', icon: '/assets/profile/icon-star.png' }
    ]
  },

  onShow() {
    const userProfile = wx.getStorageSync('userProfile')
    const token = wx.getStorageSync('token')
    if (userProfile || token) {
      this.setData({
        isLoggedIn: true,
        user: userProfile || {
          name: '社区居民',
          community: '集新社区',
          room: ''
        }
      })
    } else {
      this.setData({
        isLoggedIn: false,
        user: guestUser
      })
    }
  },

  resetLoginState() {
    wx.removeStorageSync('token')
    wx.removeStorageSync('userProfile')
    this.setData({
      isLoggedIn: false,
      user: guestUser
    })
  },

  logout() {
    wx.showModal({
      title: '退出登录',
      content: '确定要退出当前账号吗？',
      confirmText: '退出',
      confirmColor: '#ff4d18',
      success: res => {
        if (!res.confirm) {
          return
        }

        request({
          url: '/user/logout',
          method: 'POST',
          loading: false,
          showError: false
        }).then(() => {
          this.resetLoginState()
          wx.showToast({
            title: '已退出登录',
            icon: 'success'
          })
        }).catch(() => {
          this.resetLoginState()
          wx.showToast({
            title: '已退出登录',
            icon: 'success'
          })
        })
      }
    })
  },

  goHome() {
    wx.redirectTo({
      url: '/pages/index/index'
    })
  },

  goLogin() {
    wx.navigateTo({
      url: '/pages/login/login'
    })
  },

  goRegister() {
    wx.navigateTo({
      url: '/pages/user-register/user-register'
    })
  },

  goRegistrationRecords() {
    if (!this.data.isLoggedIn) {
      wx.navigateTo({
        url: '/pages/login/login'
      })
      return
    }

    wx.navigateTo({
      url: '/pages/registrationRecords/registrationRecords'
    })
  }
})
