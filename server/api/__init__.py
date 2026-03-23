"""API 路由"""
from fastapi import APIRouter
from .endpoints import problems, users, ai_service, code_runner

router = APIRouter()

router.include_router(problems.router, prefix="/problems", tags=["题目"])
router.include_router(users.router, prefix="/users", tags=["用户"])
router.include_router(ai_service.router, prefix="/ai", tags=["AI 服务"])
router.include_router(code_runner.router, prefix="/code", tags=["代码运行"])
