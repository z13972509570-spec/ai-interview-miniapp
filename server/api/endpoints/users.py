"""用户相关 API"""
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

router = APIRouter()


class UserProfile(BaseModel):
    id: int
    nickname: str
    avatar_url: Optional[str] = None
    total_solved: int = 0
    streak: int = 0
    rank: int = 0


class Submission(BaseModel):
    id: int
    problem_id: int
    code: str
    language: str
    status: str  # accepted, wrong, error
    submitted_at: datetime


@router.get("/profile", response_model=UserProfile)
async def get_profile(user_id: int = 1):
    """获取用户资料"""
    # TODO: 从数据库查询
    return {
        "id": user_id,
        "nickname": "刷题达人",
        "avatar_url": None,
        "total_solved": 42,
        "streak": 7,
        "rank": 128
    }


@router.get("/submissions", response_model=List[Submission])
async def get_submissions(user_id: int = 1, limit: int = 10):
    """获取用户提交记录"""
    # TODO: 从数据库查询
    return [
        {
            "id": i,
            "problem_id": i + 1,
            "code": "...",
            "language": "python",
            "status": "accepted",
            "submitted_at": datetime.now()
        }
        for i in range(limit)
    ]


@router.get("/rankings")
async def get_rankings(limit: int = 10):
    """获取排行榜"""
    # TODO: 从数据库查询
    return {
        "daily": [
            {"rank": i, "nickname": f"用户{i}", "solved": 50 - i}
            for i in range(1, limit + 1)
        ],
        "weekly": [
            {"rank": i, "nickname": f"用户{i}", "solved": 200 - i * 5}
            for i in range(1, limit + 1)
        ]
    }


@router.post("/profile")
async def update_profile(user_id: int, nickname: str):
    """更新用户资料"""
    # TODO: 保存到数据库
    return {"success": True, "message": "资料更新成功"}
