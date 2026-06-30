const request = require('../../utils/request')

function formatTimeText(value) {
  if (!value) {
    return ''
  }
  return String(value).replace('T', ' ').slice(0, 16)
}

function normalizeNotice(item) {
  if (!item) {
    return {}
  }
  return {
    ...item,
    noticeId: item.noticeId || item.notice_id || item.id,
    title: item.title || item.noticeTitle || item.notice_title || '社区公告',
    content: item.content || item.noticeContent || item.notice_content || '',
    publishTimeText: item.publishTimeText || item.publish_time_text || formatTimeText(item.publishTime || item.publish_time || item.createTime || item.create_time)
  }
}

Page({
  data: {
    notice: {}
  },

  onLoad(options) {
    this.loadNotice(options.noticeId)
  },

  loadNotice(noticeId) {
    request({
      url: '/home/notice/detail',
      method: 'GET',
      data: {
        noticeId
      }
    }).then(notice => {
      this.setData({
        notice: normalizeNotice(notice)
      })
    }).catch(err => {
      console.log('公告详情加载失败', err)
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
