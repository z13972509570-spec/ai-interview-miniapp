"""API 路由初始化"""
from fastapi import APIRouter
from .endpoints import problems, users, ai_service, code_runner

router = APIRouter()

# 注册路由
router.include_router(problems.router, prefix="/problems", tags=["Problems"])
router.include_router(users.router, prefix="/users", tags=["Users"])
router.include_router(ai_service.router, prefix="/ai", tags=["AI"])
router.include_router(code_runner.router, prefix="/code", tags=["Code"])
