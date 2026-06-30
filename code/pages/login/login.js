const request = require('../../utils/request')

Page({
  data: {
    phone: '',
    password: '',
    remember: true
  },

  onPhoneInput(e) {
    this.setData({
      phone: e.detail.value
    })
  },

  onPasswordInput(e) {
    this.setData({
      password: e.detail.value
    })
  },

  toggleRemember() {
    this.setData({
      remember: !this.data.remember
    })
  },

  login() {
    const phone = this.data.phone.trim()
    const password = this.data.password.trim()

    if (!phone || !password) {
      wx.showToast({
        title: '请输入手机号和密码',
        icon: 'none'
      })
      return
    }
    request({
      url: '/user/login',
      method: 'POST',
      data: {
        phone,
        password
      }
    }).then(res => {
      const token = res.token
      const userProfile = res.user || res.userProfile || {
        name: phone,
        phone,
        community: '集新社区',
        room: ''
      }

      if (token) {
        wx.setStorageSync('token', token)
      }

      wx.setStorageSync('userProfile', userProfile)

      // 修改：记住手机号
      if (this.data.remember) {
        wx.setStorageSync('rememberPhone', phone)
      } else {
        wx.removeStorageSync('rememberPhone')
      }

      wx.showToast({
        title: '登录成功',
        icon: 'success'
      })

      setTimeout(() => {
        wx.redirectTo({
          url: '/pages/index/index'
        })
      }, 500)
    }).catch(err => {
      console.log('登录失败', err)
    })
  },

  goRegister() {
    wx.navigateTo({
      url: '/pages/user-register/user-register'
    })
  },
})
