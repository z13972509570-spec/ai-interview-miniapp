"""AI 服务"""
import os
import json
from typing import Dict, List, Optional


class AIHelper:
    """AI 助手"""
    
    def __init__(self, model: str = "gpt-4"):
        self.model = model
        # TODO: 初始化 OpenAI 客户端
        
    def explain_problem(self, problem: Dict, user_code: Optional[str] = None) -> Dict:
        """解释题目思路"""
        # TODO: 调用 OpenAI API
        prompt = f"""
请解释这道算法题目：
题目：{problem['title']}
难度：{problem['difficulty']}
描述：{problem['description']}
示例：{json.dumps(problem['examples'], indent=2)}
"""
        
        return {
            "explanation": "这是一个典型的算法问题...",
            "step_by_step": [
                "第一步：理解问题要求",
                "第二步：分析输入输出",
                "第三步：设计算法",
                "第四步：编写代码",
                "第五步：测试验证"
            ],
            "complexity": {
                "time": "O(n)",
                "space": "O(n)"
            },
            "similar_problems": ["三数之和", "四数之和", "两数之和 II"]
        }
    
    def review_code(self, code: str, language: str) -> Dict:
        """审查代码"""
        prompt = f"""
审查这段 {language} 代码：
{code}
"""
        
        return {
            "review": "代码整体良好，但有以下建议：",
            "issues": [
                {"line": 5, "message": "缺少错误处理", "severity": "warning"},
                {"line": 12, "message": "建议优化时间复杂度", "severity": "info"}
            ],
            "score": 8.5
        }
    
    def generate_hint(self, problem: Dict, attempts: int) -> str:
        """生成提示"""
        hints = [
            "试试用哈希表记录已访问的元素",
            "注意边界条件",
            "考虑使用双指针",
            "可以尝试递归解法"
        ]
        
        if attempts < len(hints):
            return hints[attempts]
        return "尝试在纸上画出流程图，帮助你理解"
    
    def chat(self, question: str, context: Optional[str] = None) -> str:
        """与 AI 对话"""
        if context:
            prompt = f"""
上下文：{context}
用户提问：{question}
"""
        else:
            prompt = f"用户提问：{question}"
        
        # TODO: 调用 OpenAI
        return "这个问题的关键在于..."