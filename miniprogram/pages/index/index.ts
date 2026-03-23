// pages/index/index.ts
Page({
  data: {
    todayCount: 0,
    totalCount: 0,
    streak: 0,
    recentProblems: [] as any[],
    loading: false
  },

  onLoad() {
    this.loadDashboard();
  },

  loadDashboard() {
    this.setData({ loading: true });
    
    // TODO: 调用后端 API 获取数据
    wx.request({
      url: 'https://api.example.com/dashboard',
      method: 'GET',
      success: (res: any) => {
        this.setData({
          todayCount: res.data.today_count,
          totalCount: res.data.total_count,
          streak: res.data.streak,
          recentProblems: res.data.recent_problems,
          loading: false
        });
      },
      fail: () => {
        wx.showToast({
          title: '加载失败',
          icon: 'error'
        });
        this.setData({ loading: false });
      }
    });
  },

  goToQuestions() {
    wx.navigateTo({
      url: '/pages/question/question'
    });
  },

  goToProfile() {
    wx.navigateTo({
      url: '/pages/profile/profile'
    });
  }
});
