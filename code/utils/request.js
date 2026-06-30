
const BASE_URL = 'http://localhost:5050'
// 如果是真机调试，一般不能直接用 localhost，要换成电脑局域网 IP
// 例如：http://192.168.1.10:8080

function request(options) {
  const {
    url,
    method = 'GET',
    data = {},
    header = {},
    loading = true,
    showError = true
  } = options

  if (loading) {
    wx.showLoading({
      title: '加载中',
      mask: true
    })
  }

  const token = wx.getStorageSync('token')
  return new Promise((resolve, reject) => {
    wx.request({
      url: BASE_URL + url,
      method,
      data,
      header: {
        'content-type': 'application/json',
        ...header,
        ...(token ? { Authorization: token } : {})
      },
      success(res) {
        const statusCode = res.statusCode
        const result = res.data

        if (statusCode === 200) {
          if (result.code === 200 || result.code === 0 || result.success === true) {
            resolve(result.data || result)
          } else if (result.code === 901) {
            if (showError) {
              wx.showToast({
                title: result.info || '登录已过期',
                icon: 'none'
              })
            }
            wx.removeStorageSync('token')
            wx.removeStorageSync('userProfile')
            wx.redirectTo({
              url: '/pages/login/login'
            })
            reject(result)
          } else {
            if (showError) {
              wx.showToast({
                title: result.info || result.msg || '请求失败',
                icon: 'none'
              })
            }
            reject(result)
          }
        } 
        else if (statusCode === 401) {
          if (showError) {
            wx.showToast({
              title: '登录已过期',
              icon: 'none'
            })
          }

          wx.removeStorageSync('token')
          wx.removeStorageSync('userProfile')
          wx.redirectTo({
            url: '/pages/login/login'
          })
          reject(res)
        } else {
          if (showError) {
            wx.showToast({
              title: '服务器错误',
              icon: 'none'
            })
          }
          reject(res)
        }
      },
      fail(err) {
        if (showError) {
          wx.showToast({
            title: '网络连接失败',
            icon: 'none'
          })
        }
        reject(err)
      },
      complete() {
        if (loading) {
          wx.hideLoading()
        }
      }
    })
  })
}

module.exports = request
