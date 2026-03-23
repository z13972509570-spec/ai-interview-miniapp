"""数据库模型"""
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class User(Base):
    """用户"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    nickname = Column(String, nullable=False)
    avatar_url = Column(String)
    total_solved = Column(Integer, default=0)
    streak = Column(Integer, default=0)
    created_at = Column(DateTime, default=func.now())


class Problem(Base):
    """题目"""
    __tablename__ = "problems"
    
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    difficulty = Column(String, nullable=False)  # easy, medium, hard
    description = Column(String)
    examples = Column(String)  # JSON string
    tags = Column(String)      # JSON string
    templates = Column(String)  # JSON string


class Submission(Base):
    """提交记录"""
    __tablename__ = "submissions"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    problem_id = Column(Integer, nullable=False)
    code = Column(String)
    language = Column(String)
    status = Column(String)    # accepted, wrong, error
    execution_time = Column(Float)
    memory_used = Column(Integer)
    submitted_at = Column(DateTime, default=func.now())


class UserProblem(Base):
    """用户解题记录"""
    __tablename__ = "user_problems"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    problem_id = Column(Integer, nullable=False)
    solved = Column(Boolean, default=False)
    attempts = Column(Integer, default=0)
    last_attempt_at = Column(DateTime)


class DailyStat(Base):
    """每日统计"""
    __tablename__ = "daily_stats"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    date = Column(String, nullable=False)  # YYYY-MM-DD
    solved_count = Column(Integer, default=0)
    accuracy_rate = Column(Float, default=0)