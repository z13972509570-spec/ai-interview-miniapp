"""题目相关 API"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import random

router = APIRouter()


class Problem(BaseModel):
    id: int
    title: str
    difficulty: str  # easy, medium, hard
    description: str
    examples: List[dict]
    tags: List[str]
    templates: dict  # code templates for different languages


class ProblemListResponse(BaseModel):
    total: int
    problems: List[Problem]


@router.get("/", response_model=ProblemListResponse)
async def get_problems(
    difficulty: Optional[str] = None,
    tag: Optional[str] = None,
    page: int = 1,
    page_size: int = 20
):
    """获取题目列表"""
    # TODO: 从数据库查询
    problems = _get_sample_problems()
    
    if difficulty:
        problems = [p for p in problems if p["difficulty"] == difficulty]
    if tag:
        problems = [p for p in problems if tag in p["tags"]]
    
    return {
        "total": len(problems),
        "problems": problems[(page-1)*page_size: page*page_size]
    }


@router.get("/{problem_id}", response_model=Problem)
async def get_problem(problem_id: int):
    """获取题目详情"""
    problems = _get_sample_problems()
    for p in problems:
        if p["id"] == problem_id:
            return p
    raise HTTPException(status_code=404, detail="题目不存在")


@router.get("/random/daily")
async def get_daily_problem():
    """获取每日一题"""
    problems = _get_sample_problems()
    # 简单实现：随机选一个中等难度的
    medium = [p for p in problems if p["difficulty"] == "medium"]
    if medium:
        return random.choice(medium)
    return random.choice(problems)


def _get_sample_problems() -> List[dict]:
    """示例题目数据"""
    return [
        {
            "id": 1,
            "title": "两数之和",
            "difficulty": "easy",
            "description": "给定一个整数数组 nums 和一个整数目标值 target，请你在该数组中找出和为目标值 target 的那两个整数，并返回它们的数组下标。",
            "examples": [
                {"input": "nums = [2,7,11,15], target = 9", "output": "[0,1]"},
                {"input": "nums = [3,2,4], target = 6", "output": "[1,2]"},
            ],
            "tags": ["数组", "哈希表"],
            "templates": {
                "python": "def solution(nums: List[int], target: int) -> List[int]:\n    pass",
                "javascript": "function solution(nums, target) {\n    \n}"
            }
        },
        {
            "id": 2,
            "title": "无重复字符的最长子串",
            "difficulty": "medium",
            "description": "给定一个字符串 s，请你找出其中不含有重复字符的最长子串的长度。",
            "examples": [
                {"input": "s = 'abcabcbb'", "output": "3"},
                {"input": "s = 'bbbbb'", "output": "1"},
            ],
            "tags": ["滑动窗口", "字符串", "哈希表"],
            "templates": {
                "python": "def lengthOfLongestSubstring(s: str) -> int:\n    pass",
                "javascript": "function lengthOfLongestSubstring(s) {\n    \n}"
            }
        },
        {
            "id": 3,
            "title": "两数相加",
            "difficulty": "medium",
            "description": "给你两个非空的链表，表示两个非负整数。它们每位数字都是按照逆序的方式存储的，请你将两个数相加，并以相同形式返回一个表示和的链表。",
            "examples": [
                {"input": "l1 = [2,4,3], l2 = [5,6,4]", "output": "[7,0,8]"},
            ],
            "tags": ["链表", "数学"],
            "templates": {
                "python": "class ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next",
                "javascript": "class ListNode {\n    constructor(val) {\n        this.val = val;\n        this.next = null;\n    }\n}"
            }
        },
        {
            "id": 4,
            "title": "寻找两个正序数组的中位数",
            "difficulty": "hard",
            "description": "给定两个大小为 m 和 n 的正序（从小到大）数组 nums1 和 nums2，请你找出这两个正序数组的中位数。",
            "examples": [
                {"input": "nums1 = [1,3], nums2 = [2]", "output": "2.00000"},
                {"input": "nums1 = [1,2], nums2 = [3,4]", "output": "2.50000"},
            ],
            "tags": ["数组", "二分查找", "分治"],
            "templates": {
                "python": "def findMedianSortedArrays(nums1: List[int], nums2: List[int]) -> float:\n    pass",
                "javascript": "function findMedianSortedArrays(nums1, nums2) {\n    \n}"
            }
        },
    ]
