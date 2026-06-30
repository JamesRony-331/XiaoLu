const request = require('../../utils/request')

Page({
  data: {
    days: [
      { week: '今日', date: '08', active: true },
      { week: '周五', date: '09' },
      { week: '周六', date: '10' },
      { week: '周日', date: '11' },
      { week: '周一', date: '12' },
      { week: '周二', date: '13' },
      { week: '周三', date: '14' }
    ],
    keyword: '',
    activeStatus: 'all',
    statusFilters: [
      { label: '全部', value: 'all' },
      { label: '未开始', value: 'not_started' },
      { label: '进行中', value: 'ongoing' },
      { label: '已结束', value: 'ended' }
    ],
    activities: []
  },

  onLoad() {
    this.loadActivities()
  },

  loadActivities() {
    request({
      url: '/activity/list',
      method: 'GET',
      data: {
        keyword: this.data.keyword,
        status: this.data.activeStatus
      }
    }).then(list => {
      this.setData({
        activities: (list || []).map(item => ({
          activityId: item.activityId,
          title: item.title,
          date: item.dateText,
          address: item.address,
          status: item.statusText,
          count: item.countText,
          remainingCount: item.remainingCount,
          variant: item.variant || 'orange'
        }))
      })
    }).catch(err => {
      console.log('活动列表加载失败', err)
    })
  },

  onSearchInput(e) {
    this.setData({
      keyword: e.detail.value
    })
  },

  doSearch() {
    this.loadActivities()
  },

  selectStatus(e) {
    this.setData({
      activeStatus: e.currentTarget.dataset.status
    })
    this.loadActivities()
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
  },

  goDetail(e) {
    const activityId = e.currentTarget.dataset.activityId
    wx.navigateTo({
      url: `/pages/activity-detail/activity-detail?activityId=${activityId}`
    })
  }
})
