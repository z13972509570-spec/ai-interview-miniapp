# 📱 AI Interview Miniapp

> 微信小程序 — AI 驱动的代码面试刷题助手

[![Stars](https://img.shields.io/github/stars/z13972509570-spec/ai-interview-miniapp)](https://github.com/z13972509570-spec/ai-interview-miniapp/stargazers)
[![License](https://img.shields.io/github/license/z13972509570-spec/ai-interview-miniapp)](LICENSE)

## ✨ 功能特性

| 功能 | 描述 |
|------|------|
| 📝 **智能刷题** | LeetCode 热题 100、每日一题、分类刷题 |
| 🤖 **AI 讲解** | AI 逐步讲解题目思路，个性化辅导 |
| ▶️ **代码运行** | 小程序内运行代码，实时查看结果 |
| 📊 **错题本** | 自动收集错题，智能复习提醒 |
| 🏆 **排行榜** | 好友 PK、今日刷题榜 |

## 🛠️ 技术栈

- **前端**：微信小程序 + TypeScript + Vant UI
- **后端**：Python FastAPI / Node.js Express
- **AI**：OpenAI API / Ollama 本地模型
- **数据库**：PostgreSQL + Redis
- **代码运行**：Judge0 CE API

## 📁 项目结构

```
ai-interview-miniapp/
├── miniprogram/           # 微信小程序前端
│   ├── pages/
│   │   ├── index/        # 首页
│   │   ├── question/     # 题目页
│   │   ├── code/         # 代码编辑器
│   │   ├── ai_chat/     # AI 讲解
│   │   └── profile/     # 个人中心
│   ├── components/       # 公共组件
│   ├── utils/           # 工具函数
│   └── styles/           # 全局样式
├── server/               # 后端服务
│   ├── api/             # API 路由
│   ├── services/        # 业务逻辑
│   ├── models/          # 数据模型
│   └── ai/              # AI 服务
├── problems/             # 题库数据
└── tests/               # 测试文件
```

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/z13972509570-spec/ai-interview-miniapp.git
cd ai-interview-miniapp
```

### 2. 小程序开发

```bash
# 在微信开发者工具中打开 miniprogram 目录
# 或者使用 CLI
npm install -g @wechat-miniprogram/cli
```

### 3. 后端服务（可选）

```bash
cd server

# Python 版本
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn main:app --reload

# 或 Node.js 版本
npm install
npm run dev
```

## 📝 配置

### 环境变量

```env
# .env
DATABASE_URL=postgresql://user:pass@localhost:5432/interview
REDIS_URL=redis://localhost:6379
OPENAI_API_KEY=sk-xxx
JUDGE0_API_KEY=xxx
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 License

MIT License - 详见 [LICENSE](LICENSE) 文件
