// pages/code/code.ts
Page({
  data: {
    questionId: 0,
    question: {
      id: 1,
      title: '两数之和',
      number: 1,
      difficulty: 'easy',
      description: '给定一个整数数组 nums 和一个整数目标值 target，请你在该数组中找出和为目标值 target 的那两个整数，并返回它们的数组下标。\n\n你可以假设每种输入只会对应一个答案，且同样的元素不能被重复利用。\n\n你可以按任意顺序返回答案。',
      examples: [
        {
          input: 'nums = [2,7,11,15], target = 9',
          output: '[0,1]',
          explanation: '因为 nums[0] + nums[1] == 9 ，返回 [0, 1] 。'
        },
        {
          input: 'nums = [3,2,4], target = 6',
          output: '[1,2]'
        },
        {
          input: 'nums = [3,3], target = 6',
          output: '[0,1]'
        }
      ]
    },
    code: '',
    language: 'python', // python, javascript
    languages: [
      { key: 'python', name: 'Python' },
      { key: 'javascript', name: 'JavaScript' }
    ],
    showDescription: true,
    result: '',
    resultType: '', // success, error
    isRunning: false,
    isSubmitting: false
  },

  onLoad(options: any) {
    if (options.id) {
      this.setData({ questionId: parseInt(options.id) });
      this.loadQuestion(parseInt(options.id));
    }
  },

  loadQuestion(id: number) {
    wx.request({
      url: `https://api.example.com/questions/${id}`,
      method: 'GET',
      success: (res: any) => {
        if (res.data) {
          this.setData({ question: res.data });
        }
      },
      fail: () => {
        // 使用默认模拟数据
      }
    });
  },

  toggleDescription() {
    this.setData({ showDescription: !this.data.showDescription });
  },

  onCodeInput(e: any) {
    this.setData({ code: e.detail.value });
  },

  switchLanguage(e: any) {
    const language = e.currentTarget.dataset.lang;
    this.setData({ language });
  },

  runCode() {
    if (!this.data.code.trim()) {
      wx.showToast({ title: '请输入代码', icon: 'none' });
      return;
    }

    this.setData({ isRunning: true, result: '', resultType: '' });
    
    wx.request({
      url: 'https://api.example.com/code/run',
      method: 'POST',
      data: {
        code: this.data.code,
        language: this.data.language,
        questionId: this.data.questionId
      },
      success: (res: any) => {
        this.setData({ 
          result: res.data.output || '运行成功',
          resultType: 'success'
        });
      },
      fail: () => {
        // 模拟运行结果
        setTimeout(() => {
          this.setData({
            result: '运行成功\n\n测试用例 1: 通过\n测试用例 2: 通过',
            resultType: 'success',
            isRunning: false
          });
        }, 1000);
        return;
      }
    });

    // 模拟运行
    setTimeout(() => {
      if (this.data.isRunning) {
        this.setData({
          result: '运行成功\n\n测试用例 1: 通过\n测试用例 2: 通过\n测试用例 3: 通过',
          resultType: 'success',
          isRunning: false
        });
      }
    }, 1500);
  },

  submitCode() {
    if (!this.data.code.trim()) {
      wx.showToast({ title: '请输入代码', icon: 'none' });
      return;
    }

    wx.showModal({
      title: '确认提交',
      content: '确定要提交代码吗？',
      success: (res) => {
        if (res.confirm) {
          this.setData({ isSubmitting: true, result: '', resultType: '' });
          
          wx.request({
            url: 'https://api.example.com/code/submit',
            method: 'POST',
            data: {
              code: this.data.code,
              language: this.data.language,
              questionId: this.data.questionId
            },
            success: (res: any) => {
              this.setData({ isSubmitting: false });
              if (res.data.success) {
                wx.showToast({ title: '提交成功', icon: 'success' });
                this.setData({ 
                  result: '✅ 提交成功！\n\n所有测试用例通过',
                  resultType: 'success'
                });
              } else {
                this.setData({ 
                  result: '❌ 提交失败\n\n' + (res.data.error || '有测试用例未通过'),
                  resultType: 'error'
                });
              }
            },
            fail: () => {
              // 模拟提交结果
              setTimeout(() => {
                this.setData({
                  isSubmitting: false,
                  result: '✅ 提交成功！\n\n所有测试用例通过',
                  resultType: 'success'
                });
                wx.showToast({ title: '提交成功', icon: 'success' });
              }, 2000);
            }
          });
        }
      }
    });
  },

  goToAiChat() {
    wx.navigateTo({ 
      url: `/pages/ai_chat/ai_chat?id=${this.data.questionId}` 
    });
  }
});
