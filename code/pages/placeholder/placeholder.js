Page({
  data: {
    title: '功能建设中'
  },

  onLoad(options) {
    this.setData({
      title: options.title || '功能建设中'
    })
  },

  goBack() {
    const pages = getCurrentPages()
    if (pages.length > 1) {
      wx.navigateBack()
      return
    }
    wx.redirectTo({
      url: '/pages/index/index'
    })
  }
})
