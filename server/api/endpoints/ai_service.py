"""AI 服务 API"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import json

router = APIRouter()


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    problem_id: int
    question: str
    history: Optional[List[ChatMessage]] = []


class ChatResponse(BaseModel):
    answer: str
    success: bool = True


@router.post("/chat", response_model=ChatResponse)
async def ai_chat(request: ChatRequest):
    """AI 对话接口"""
    # TODO: 调用 OpenAI API
    # 示例回复
    answer = generate_sample_response(request.question, request.problem_id)
    
    return ChatResponse(answer=answer)


@router.post("/explain/{problem_id}")
async def explain_problem(problem_id: int):
    """AI 讲解题目"""
    # TODO: 生成题目讲解
    return {
        "problem_id": problem_id,
        "explanation": """
## 题目分析

这是一道经典的算法题，考察的核心知识点是...

## 解题思路

1. **暴力解法**：时间复杂度 O(n²)
2. **优化解法**：使用哈希表，时间复杂度 O(n)

## 代码实现

```python
def solution(nums, target):
    # 使用哈希表存储
    seen = {}
    for i, num in enumerate(nums):
        if target - num in seen:
            return [seen[target - num], i]
        seen[num] = i
    return []
```

## 复杂度分析

- 时间复杂度：O(n)
- 空间复杂度：O(n)
        """
    }


@router.post("/hint/{problem_id}")
async def get_hint(problem_id: int, level: int = 1):
    """获取提示"""
    hints = {
        1: ["提示1: 考虑使用哈希表", "提示2: 遍历数组时记录已访问元素"],
        2: ["提示1: 使用滑动窗口", "提示2: 维护一个窗口，记录字符出现次数"]
    }
    
    problem_hints = hints.get(problem_id, ["暂无提示"])
    return {
        "problem_id": problem_id,
        "hint": problem_hints[min(level - 1, len(problem_hints) - 1)]
    }


def generate_sample_response(question: str, problem_id: int) -> str:
    """生成示例回复"""
    responses = {
        "思路": "这道题的核心思路是使用双指针技巧。首先...",
        "技巧": "这道题的技巧在于使用哈希表来优化查找...",
        "提示": "你可以尝试从以下几个方面思考：\n1. 是否需要遍历所有元素？\n2. 能否利用已计算的结果？",
        "优化": "当前解法可以优化的地方：\n1. 减少不必要的遍历\n2. 使用更高效的数据结构"
    }
    
    for keyword, response in responses.items():
        if keyword in question:
            return response
    
    return f"这是一个很好的问题！对于这道题（ID: {problem_id}），我建议你从以下几个方面思考：\n\n1. 理解题意\n2. 分析输入输出\n3. 考虑边界情况\n4. 选择合适的数据结构"
