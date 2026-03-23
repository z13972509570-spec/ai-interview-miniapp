// pages/profile/profile.ts
Page({
  data: {
    userInfo: {
      nickname: '未登录',
      avatar: '/assets/icons/default-avatar.png',
      level: '初级刷题者'
    },
    stats: {
      totalSolved: 0,
      correctRate: 0,
      rank: '--',
      streak: 0
    },
    features: [
      { icon: '❌', name: '错题本', desc: '查看错题记录' },
      { icon: '⭐', name: '我的收藏', desc: '收藏的题' },
      { icon: '📊', name: '刷题记录', desc: '历史统计' },
      { icon: '⚙️', name: '设置', desc: '偏好设置' }
    ],
    dailyRecommend: {
      title: '每日一题',
      problemId: 1,
      problemTitle: '两数之和',
      difficulty: 'easy'
    }
  },

  onLoad() {
    this.loadUserInfo();
    this.loadStats();
  },

  loadUserInfo() {
    // 获取微信用户信息
    wx.getSetting({
      success: (res) => {
        if (res.authSetting['scope.userInfo']) {
          wx.getUserInfo({
            success: (userRes) => {
              const userInfo = userRes.userInfo;
              this.setData({
                userInfo: {
                  nickname: userInfo.nickName,
                  avatar: userInfo.avatarUrl,
                  level: this.calculateLevel(this.data.stats.totalSolved)
                }
              });
            }
          });
        }
      }
    });

    // 从后端获取更详细的用户信息
    wx.request({
      url: 'https://api.example.com/users/profile',
      method: 'GET',
      header: {
        'Authorization': 'Bearer ' + wx.getStorageSync('token')
      },
      success: (res: any) => {
        if (res.data) {
          this.setData({
            userInfo: {
              ...this.data.userInfo,
              level: this.calculateLevel(res.data.total_solved)
            }
          });
        }
      }
    });
  },

  loadStats() {
    wx.request({
      url: 'https://api.example.com/users/stats',
      method: 'GET',
      header: {
        'Authorization': 'Bearer ' + wx.getStorageSync('token')
      },
      success: (res: any) => {
        if (res.data) {
          this.setData({
            stats: {
              totalSolved: res.data.total_solved || 0,
              correctRate: res.data.correct_rate || 0,
              rank: res.data.rank || '--',
              streak: res.data.streak || 0
            }
          });
        }
      },
      fail: () => {
        // 使用默认数据
        this.setData({
          stats: {
            totalSolved: 128,
            correctRate: 78.5,
            rank: 1024,
            streak: 7
          }
        });
      }
    });
  },

  calculateLevel(solved: number): string {
    if (solved >= 500) return '算法大师';
    if (solved >= 200) return '资深刷题者';
    if (solved >= 100) return '中级刷题者';
    if (solved >= 50) return '初级刷题者';
    return '刷题新手';
  },

  onFeatureTap(e: any) {
    const index = e.currentTarget.dataset.index;
    const feature = this.data.features[index];
    
    const routes: Record<string, string> = {
      '错题本': '/pages/mistakes/mistakes',
      '我的收藏': '/pages/favorites/favorites',
      '刷题记录': '/pages/history/history',
      '设置': '/pages/settings/settings'
    };

    const route = routes[feature.name];
    if (route) {
      wx.navigateTo({ url: route });
    } else {
      wx.showToast({
        title: '功能开发中',
        icon: 'none'
      });
    }
  },

  goToDailyProblem() {
    wx.navigateTo({
      url: '/pages/code/code?problemId=' + this.data.dailyRecommend.problemId
    });
  },

  onLogin() {
    wx.login({
      success: (res) => {
        if (res.code) {
          // 调用后端登录接口
          wx.request({
            url: 'https://api.example.com/auth/login',
            method: 'POST',
            data: { code: res.code },
            success: (loginRes: any) => {
              if (loginRes.data && loginRes.data.token) {
                wx.setStorageSync('token', loginRes.data.token);
                this.loadUserInfo();
                this.loadStats();
                wx.showToast({ title: '登录成功', icon: 'success' });
              }
            }
          });
        }
      }
    });
  }
});
