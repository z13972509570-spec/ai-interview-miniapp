// pages/question/question.ts
Page({
  data: {
    searchKeyword: '',
    difficultyFilter: 'all', // all, easy, medium, hard
    selectedTags: [] as string[],
    tags: ['数组', '字符串', '链表', '树', '图', '动态规划', '贪心', '回溯', '排序', '二分查找'],
    questions: [] as any[],
    filteredQuestions: [] as any[],
    loading: false,
    page: 1,
    pageSize: 20,
    hasMore: true
  },

  onLoad() {
    this.loadQuestions();
  },

  loadQuestions() {
    this.setData({ loading: true });
    wx.request({
      url: 'https://api.example.com/questions',
      method: 'GET',
      data: {
        page: this.data.page,
        pageSize: this.data.pageSize
      },
      success: (res: any) => {
        const questions = res.data.questions || [];
        this.setData({
          questions: [...this.data.questions, ...questions],
          filteredQuestions: this.filterQuestions([...this.data.questions, ...questions]),
          hasMore: questions.length >= this.data.pageSize,
          loading: false,
          page: this.data.page + 1
        });
      },
      fail: () => {
        // 使用模拟数据
        const mockQuestions = this.getMockQuestions();
        this.setData({
          questions: mockQuestions,
          filteredQuestions: mockQuestions,
          loading: false
        });
      }
    });
  },

  getMockQuestions(): any[] {
    return [
      { id: 1, title: '两数之和', difficulty: 'easy', tags: ['数组', '哈希表'], number: 1 },
      { id: 2, title: '两数相加', difficulty: 'medium', tags: ['链表', '数学'], number: 2 },
      { id: 3, title: '无重复字符的最长子串', difficulty: 'medium', tags: ['字符串', '滑动窗口'], number: 3 },
      { id: 4, title: '寻找两个正序数组的中位数', difficulty: 'hard', tags: ['数组', '二分查找'], number: 4 },
      { id: 5, title: '最长回文子串', difficulty: 'medium', tags: ['字符串', '动态规划'], number: 5 },
      { id: 6, title: '正则表达式匹配', difficulty: 'hard', tags: ['字符串', '动态规划', '回溯'], number: 10 },
      { id: 7, title: '盛最多水的容器', difficulty: 'medium', tags: ['数组', '双指针'], number: 11 },
      { id: 8, title: '三数之和', difficulty: 'medium', tags: ['数组', '排序'], number: 15 },
      { id: 9, title: '合并两个有序链表', difficulty: 'easy', tags: ['链表', '递归'], number: 21 },
      { id: 10, title: '爬楼梯', difficulty: 'easy', tags: ['动态规划'], number: 70 }
    ];
  },

  filterQuestions(questions: any[]): any[] {
    let filtered = [...questions];
    
    // 搜索过滤
    if (this.data.searchKeyword) {
      const keyword = this.data.searchKeyword.toLowerCase();
      filtered = filtered.filter(q => 
        q.title.toLowerCase().includes(keyword) || 
        q.number.toString().includes(keyword)
      );
    }
    
    // 难度过滤
    if (this.data.difficultyFilter !== 'all') {
      filtered = filtered.filter(q => q.difficulty === this.data.difficultyFilter);
    }
    
    // 标签过滤
    if (this.data.selectedTags.length > 0) {
      filtered = filtered.filter(q => 
        q.tags.some((tag: string) => this.data.selectedTags.includes(tag))
      );
    }
    
    return filtered;
  },

  onSearchInput(e: any) {
    this.setData({ searchKeyword: e.detail.value });
    this.setData({ filteredQuestions: this.filterQuestions(this.data.questions) });
  },

  onDifficultyChange(e: any) {
    const difficulty = e.currentTarget.dataset.difficulty;
    this.setData({ difficultyFilter: difficulty });
    this.setData({ filteredQuestions: this.filterQuestions(this.data.questions) });
  },

  onTagToggle(e: any) {
    const tag = e.currentTarget.dataset.tag;
    const selectedTags = [...this.data.selectedTags];
    const index = selectedTags.indexOf(tag);
    
    if (index > -1) {
      selectedTags.splice(index, 1);
    } else {
      selectedTags.push(tag);
    }
    
    this.setData({ selectedTags });
    this.setData({ filteredQuestions: this.filterQuestions(this.data.questions) });
  },

  clearTagFilter() {
    this.setData({ selectedTags: [], difficultyFilter: 'all' });
    this.setData({ filteredQuestions: this.filterQuestions(this.data.questions) });
  },

  goToQuestion(e: any) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({ url: `/pages/code/code?id=${id}` });
  },

  goToAiChat(e: any) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({ url: `/pages/ai_chat/ai_chat?id=${id}` });
  },

  onReachBottom() {
    if (this.data.hasMore && !this.data.loading) {
      this.loadQuestions();
    }
  },

  onPullDownRefresh() {
    this.setData({
      questions: [],
      filteredQuestions: [],
      page: 1,
      hasMore: true
    });
    this.loadQuestions();
    wx.stopPullDownRefresh();
  }
});
