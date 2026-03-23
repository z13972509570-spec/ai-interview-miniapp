// pages/ai_chat/ai_chat.ts
interface Message {
  role: 'user' | 'ai';
  content: string;
  time: string;
}

Page({
  data: {
    problemId: 0,
    problemTitle: '',
    messages: [] as Message[],
    inputValue: '',
    loading: false,
    quickQuestions: [
      '给我讲解解题思路',
      '这题有什么技巧？',
      '给我一个提示',
      '提供优化方案'
    ]
  },

  onLoad(options: any) {
    if (options.problemId) {
      this.setData({ problemId: parseInt(options.problemId) });
      this.loadProblemInfo();
    }
    this.initChat();
  },

  loadProblemInfo() {
    // TODO: 从后端获取题目信息
    wx.request({
      url: 'https://api.example.com/problems/' + this.data.problemId,
      method: 'GET',
      success: (res: any) => {
        if (res.data) {
          this.setData({ problemTitle: res.data.title });
        }
      }
    });
  },

  initChat() {
    // 初始化欢迎消息
    const welcomeMsg: Message = {
      role: 'ai',
      content: '你好！我是你的 AI 面试助手。有什么问题可以问我，我会尽力帮你解答。',
      time: this.formatTime(new Date())
    };
    this.setData({ messages: [welcomeMsg] });
  },

  onInputChange(e: any) {
    this.setData({ inputValue: e.detail.value });
  },

  sendMessage() {
    const content = this.data.inputValue.trim();
    if (!content || this.data.loading) return;

    // 添加用户消息
    const userMsg: Message = {
      role: 'user',
      content,
      time: this.formatTime(new Date())
    };
    const messages = [...this.data.messages, userMsg];
    this.setData({ messages, inputValue: '', loading: true });

    // 调用 AI 服务
    this.callAI(content);
  },

  callAI(question: string) {
    wx.request({
      url: 'https://api.example.com/ai/chat',
      method: 'POST',
      data: {
        problem_id: this.data.problemId,
        question,
        history: this.data.messages.slice(-10) // 保留最近10条对话
      },
      success: (res: any) => {
        const aiMsg: Message = {
          role: 'ai',
          content: res.data?.answer || '抱歉，我暂时无法回答这个问题。',
          time: this.formatTime(new Date())
        };
        this.setData({
          messages: [...this.data.messages, aiMsg],
          loading: false
        });
      },
      fail: () => {
        // 如果 API 不可用，使用本地模拟回复
        const aiMsg: Message = {
          role: 'ai',
          content: '这是一个好问题！让我来分析一下...\n\n1. 首先分析题目要求\n2. 确定解题思路\n3. 编写代码实现',
          time: this.formatTime(new Date())
        };
        this.setData({
          messages: [...this.data.messages, aiMsg],
          loading: false
        });
      }
    });
  },

  onQuickQuestion(e: any) {
    const question = e.currentTarget.dataset.question;
    this.setData({ inputValue: question });
    this.sendMessage();
  },

  formatTime(date: Date): string {
    const h = date.getHours().toString().padStart(2, '0');
    const m = date.getMinutes().toString().padStart(2, '0');
    return `${h}:${m}`;
  }
});
