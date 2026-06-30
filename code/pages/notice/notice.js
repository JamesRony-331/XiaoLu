const request = require('../../utils/request')

function formatTimeText(value) {
  if (!value) {
    return ''
  }
  return String(value).replace('T', ' ').slice(0, 16)
}

function pickList(data) {
  if (Array.isArray(data)) {
    return data
  }
  if (!data) {
    return []
  }
  return data.list || data.records || data.rows || data.items || []
}

function normalizeNotice(item) {
  const noticeId = item.noticeId || item.notice_id || item.id
  return {
    ...item,
    noticeId,
    title: item.title || item.noticeTitle || item.notice_title || '社区公告',
    content: item.content || item.noticeContent || item.notice_content || '',
    publishTimeText: item.publishTimeText || item.publish_time_text || formatTimeText(item.publishTime || item.publish_time || item.createTime || item.create_time)
  }
}

Page({
  data: {
    loading: true,
    notices: []
  },

  onLoad() {
    this.loadNotices()
  },

  loadNotices() {
    this.setData({
      loading: true
    })

    request({
      url: '/home/notices',
      method: 'GET',
      data: {
        limit: 50
      },
      loading: false
    }).then(list => {
      this.setData({
        notices: pickList(list).map(normalizeNotice),
        loading: false
      })
    }).catch(err => {
      console.log('公告列表加载失败', err)
      this.setData({
        notices: [],
        loading: false
      })
    })
  },

  goDetail(e) {
    const noticeId = e.currentTarget.dataset.noticeId
    if (!noticeId) {
      wx.showToast({
        title: '公告信息不完整',
        icon: 'none'
      })
      return
    }

    wx.navigateTo({
      url: `/pages/notice-detail/notice-detail?noticeId=${noticeId}`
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
