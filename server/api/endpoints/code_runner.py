"""代码运行 API"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import subprocess
import tempfile
import os

router = APIRouter()

# 支持的语言
SUPPORTED_LANGUAGES = ["python", "javascript", "java", "cpp", "go"]


class CodeRunRequest(BaseModel):
    code: str
    language: str
    input: Optional[str] = None
    timeout: int = 5  # 超时时间（秒）


class CodeRunResponse(BaseModel):
    output: str
    error: Optional[str] = None
    execution_time: float
    memory_used: Optional[int] = None


@router.post("/run", response_model=CodeRunResponse)
async def run_code(request: CodeRunRequest):
    """运行代码"""
    if request.language not in SUPPORTED_LANGUAGES:
        raise HTTPException(
            status_code=400,
            detail=f"不支持的语言: {request.language}，支持的语言: {SUPPORTED_LANGUAGES}"
        )
    
    # 创建临时文件
    suffix_map = {
        "python": ".py",
        "javascript": ".js",
        "java": ".java",
        "cpp": ".cpp",
        "go": ".go"
    }
    
    with tempfile.NamedTemporaryFile(
        mode='w',
        suffix=suffix_map[request.language],
        delete=False
    ) as f:
        f.write(request.code)
        temp_file = f.name
    
    try:
        import time
        start_time = time.time()
        
        # 执行代码
        if request.language == "python":
            cmd = ["python3", temp_file]
        elif request.language == "javascript":
            cmd = ["node", temp_file]
        else:
            return {
                "output": "",
                "error": f"暂不支持 {request.language} 的在线运行",
                "execution_time": 0
            }
        
        result = subprocess.run(
            cmd,
            input=request.input or "",
            capture_output=True,
            text=True,
            timeout=request.timeout
        )
        
        execution_time = time.time() - start_time
        
        return {
            "output": result.stdout,
            "error": result.stderr if result.returncode != 0 else None,
            "execution_time": round(execution_time, 3)
        }
        
    except subprocess.TimeoutExpired:
        return {
            "output": "",
            "error": f"代码执行超时（超过 {request.timeout} 秒）",
            "execution_time": request.timeout
        }
    except Exception as e:
        return {
            "output": "",
            "error": str(e),
            "execution_time": 0
        }
    finally:
        # 清理临时文件
        if os.path.exists(temp_file):
            os.remove(temp_file)


@router.post("/submit")
async def submit_code(
    problem_id: int,
    code: str,
    language: str = "python"
):
    """提交代码（运行测试用例）"""
    # TODO: 运行测试用例并保存提交记录
    
    # 模拟执行
    return {
        "status": "accepted",  # accepted, wrong_answer, time_limit, memory_limit, runtime_error
        "test_results": [
            {"input": "1 2", "expected": "3", "actual": "3", "passed": True},
            {"input": "0 0", "expected": "0", "actual": "0", "passed": True},
        ],
        "execution_time": 0.023,
        "memory_used": 10240
    }
