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
    publishTimeText: item.publishTimeText || item.publish_time_text || formatTimeText(item.publishTime || item.publish_time || item.createTime || item.create_time)
  }
}

Page({
  data: {
    services: [
      { id: 'notice', name: '社区公告', type: 'emoji', icon: '📢', target: 'notice' },
      { id: 'activity', name: '活动中心', type: 'emoji', icon: '🛍️', target: 'activity' },
      { id: 'registration', name: '我的报名', type: 'emoji', icon: '📋', target: 'registration' },
      { id: 'service', name: '社区服务', type: 'image', icon: '/assets/home/icon-home.png', target: 'service' }
    ],
    banners: [],
    notices: [],
    activities: []
  },

  onLoad() {
    this.loadBanners()
    this.loadNotices()
    this.loadHomeActivities()
  },

  loadBanners() {
    request({
      url: '/home/banners',
      method: 'GET',
      loading: false
    }).then(list => {
      this.setData({
        banners: list || []
      })
    }).catch(err => {
      wx.showToast({
        title: '数据加载失败',
        icon: 'none'
      })
      console.log('轮播图加载失败', err)
    })
  },

  loadNotices() {
    request({
      url: '/home/notices',
      method: 'GET',
      data: {
        limit: 3
      },
      loading: false
    }).then(list => {
      this.setData({
        notices: pickList(list).map(normalizeNotice)
      })
    }).catch(err => {
      console.log('公告加载失败', err)
    })
  },

  loadHomeActivities() {
    request({
      url: '/activity/list',
      method: 'GET',
      data: {
        limit: 4
      },
      loading: false
    }).then(list => {
      this.setData({
        activities: (list || []).map(item => ({
          activityId: item.activityId,
          title: item.title,
          date: item.dateText,
          signupDate: item.signupDateText,
          address: item.address,
          remainingCount: item.remainingCount,
          image: item.coverImage
        }))
      })
    }).catch(err => {
      console.log('首页活动加载失败', err)
    })
  },

  handleBannerTap(e) {
    const item = this.data.banners[e.currentTarget.dataset.index]
    if (!item) {
      return
    }
    if (item.linkType === 'activity') {
      wx.navigateTo({
        url: `/pages/activity-detail/activity-detail?activityId=${item.linkId}`
      })
    } else if (item.linkType === 'notice') {
      wx.navigateTo({
        url: `/pages/notice-detail/notice-detail?noticeId=${item.linkId}`
      })
    }
  },

  goNoticeDetail(e) {
    const noticeId = e.currentTarget.dataset.noticeId
    wx.navigateTo({
      url: `/pages/notice-detail/notice-detail?noticeId=${noticeId}`
    })
  },

  goRegistrationRecords() {
    const token = wx.getStorageSync('token')
    if (!token) {
      wx.navigateTo({
        url: '/pages/login/login'
      })
      return
    }
    wx.navigateTo({
      url: '/pages/registrationRecords/registrationRecords'
    })
  },

  goPlaceholder() {
    wx.navigateTo({
      url: '/pages/placeholder/placeholder?title=社区服务'
    })
  },

  goActivity(e) {
    const activityId = e && e.currentTarget.dataset.activityId
    if (activityId) {
      wx.navigateTo({
        url: `/pages/activity-detail/activity-detail?activityId=${activityId}`
      })
      return
    }

    wx.navigateTo({
      url: '/pages/activity/activity'
    })
  },

  goProfile() {
    wx.navigateTo({
      url: '/pages/profile/profile'
    })
  },

  handleServiceTap(e) {
    const { target } = e.currentTarget.dataset
    if (target === 'activity') {
      this.goActivity()
    } else if (target === 'notice') {
      wx.navigateTo({
        url: '/pages/notice/notice'
      })
    } else if (target === 'registration') {
      this.goRegistrationRecords()
    } else if (target === 'service') {
      this.goPlaceholder()
    }
  }
})
