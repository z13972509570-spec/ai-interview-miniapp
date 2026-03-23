"""AI 服务 API"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import os

router = APIRouter()


class AIExplainRequest(BaseModel):
    problem_id: int
    code: Optional[str] = None
    user_question: Optional[str] = None


class AIExplainResponse(BaseModel):
    explanation: str
    suggestions: list


@router.post("/explain", response_model=AIExplainResponse)
async def explain_problem(request: AIExplainRequest):
    """AI 解释题目思路"""
    # TODO: 调用 OpenAI API
    openai_api_key = os.getenv("OPENAI_API_KEY")
    
    if not openai_api_key:
        return {
            "explanation": "这是一个经典的算法题目。\n\n**思路分析：**\n1. 使用哈希表存储已遍历的元素\n2. 遍历数组，对于每个元素，检查 target - num 是否在哈希表中\n3. 如果存在，返回两个数的下标\n\n**时间复杂度：** O(n)\n**空间复杂度：** O(n)",
            "suggestions": [
                "考虑使用字典（哈希表）来存储已遍历的元素",
                "注意边界条件的处理",
                "可以尝试双指针方法作为对比"
            ]
        }
    
    # 实际调用 OpenAI
    # from openai import OpenAI
    # client = OpenAI(api_key=openai_api_key)
    # response = client.chat.completions.create(...)
    
    return {
        "explanation": "AI 解释内容...",
        "suggestions": []
    }


@router.post("/review")
async def review_code(code: str, language: str = "python"):
    """AI 代码审查"""
    # TODO: 调用 OpenAI API 进行代码审查
    return {
        "review": "代码整体良好，但有一些可以改进的地方：\n\n1. 可以添加类型注解\n2. 建议增加错误处理\n3. 时间复杂度可以进一步优化",
        "issues": [
            {"line": 1, "severity": "warning", "message": "缺少类型注解"},
            {"line": 5, "severity": "info", "message": "可以考虑用列表推导式"}
        ]
    }


@router.post("/hint")
async def get_hint(problem_id: int, attempt: int = 1):
    """获取提示"""
    hints = [
        "尝试使用哈希表来存储已访问的元素",
        "注意题目要求返回的是下标，不是元素值",
        "边界情况：数组中可能有重复元素"
    ]
    
    if 0 < attempt <= len(hints):
        return {"hint": hints[attempt - 1]}
    
    return {"hint": "没有更多提示了"}


@router.post("/chat")
async def chat_with_ai(message: str, context: Optional[str] = None):
    """与 AI 对话"""
    # TODO: 实现 RAG 或对话上下文
    return {
        "response": f"你刚才说的是：{message}\n\n作为 AI 面试助手，我可以帮你：\n1. 解释算法思路\n2. 审查代码\n3. 给出提示\n4. 推荐类似题目"
    }
