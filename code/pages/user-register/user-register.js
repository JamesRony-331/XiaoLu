const request = require('../../utils/request')

Page({
  data: {
    name: '',
    phone: '',
    community: '集新社区',
    room: '',
    password: '',
    confirmPassword: '',
    agreed: true
  },

  onInput(e) {
    const field = e.currentTarget.dataset.field
    this.setData({
      [field]: e.detail.value
    })
  },

  toggleAgree() {
    this.setData({
      agreed: !this.data.agreed
    })
  },

  submit() {
    const form = {
      name: this.data.name.trim(),
      phone: this.data.phone.trim(),
      community: this.data.community.trim(),
      room: this.data.room.trim(),
      password: this.data.password.trim(),
      confirmPassword: this.data.confirmPassword.trim()
    }

    if (!form.name || !form.phone || !form.room || !form.password || !form.confirmPassword) {
      wx.showToast({
        title: '请填写完整信息',
        icon: 'none'
      })
      return
    }

    if (form.phone.length !== 11) {
      wx.showToast({
        title: '请输入11位手机号',
        icon: 'none'
      })
      return
    }

    if (form.password !== form.confirmPassword) {
      wx.showToast({
        title: '两次密码不一致',
        icon: 'none'
      })
      return
    }

    if (!this.data.agreed) {
      wx.showToast({
        title: '请先同意服务协议',
        icon: 'none'
      })
      return
    }

    request({
      url: '/user/register',
      method: 'POST',
      data: form
    }).then(() => {
      wx.showToast({
        title: '注册成功',
        icon: 'success'
      })

      setTimeout(() => {
        wx.redirectTo({
          url: '/pages/login/login'
        })
      }, 600)
    }).catch(err => {
      console.log('注册失败', err)
    })
  },

  goLogin() {
    wx.redirectTo({
      url: '/pages/login/login'
    })
  }
})
