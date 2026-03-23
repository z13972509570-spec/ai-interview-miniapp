"""用户相关 API"""
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional

router = APIRouter()


class UserBase(BaseModel):
    nickname: str
    avatar_url: Optional[str] = None


class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    id: int
    total_solved: int
    streak: int

    class Config:
        from_attributes = True


class UserStats(BaseModel):
    total_solved: int
    correct_rate: float
    rank: int
    streak: int


@router.get("/profile", response_model=UserResponse)
async def get_user_profile():
    """获取用户资料"""
    # TODO: 从数据库查询
    return {
        "id": 1,
        "nickname": "刷题新手",
        "avatar_url": "",
        "total_solved": 128,
        "streak": 7
    }


@router.get("/stats", response_model=UserStats)
async def get_user_stats():
    """获取用户统计"""
    # TODO: 从数据库计算
    return {
        "total_solved": 128,
        "correct_rate": 78.5,
        "rank": 1024,
        "streak": 7
    }


@router.get("/problems")
async def get_user_problems(status: Optional[str] = None):
    """获取用户解题记录"""
    # TODO: 从数据库查询
    return {
        "total": 10,
        "problems": [
            {"problem_id": 1, "title": "两数之和", "status": "solved", "attempts": 1},
            {"problem_id": 2, "title": "无重复字符的最长子串", "status": "attempted", "attempts": 3},
        ]
    }


@router.get("/mistakes")
async def get_user_mistakes():
    """获取用户错题本"""
    return {
        "total": 5,
        "problems": [
            {"problem_id": 3, "title": "三数之和", "error_count": 2},
        ]
    }


@router.get("/favorites")
async def get_user_favorites():
    """获取用户收藏"""
    return {
        "total": 10,
        "problems": [
            {"problem_id": 1, "title": "两数之和"},
        ]
    }
