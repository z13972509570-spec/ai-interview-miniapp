"""FastAPI 后端服务"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import router

app = FastAPI(
    title="AI Interview API",
    description="AI 面试刷题助手后端服务",
    version="1.0.0"
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(router, prefix="/api/v1")


@app.get("/")
async def root():
    return {"message": "AI Interview API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
