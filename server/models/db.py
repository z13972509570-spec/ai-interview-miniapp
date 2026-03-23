"""数据库模型和连接"""
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Text
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator, AsyncGenerator
import redis.asyncio as aioredis
import redis

from config import settings

Base = declarative_base()


# ==================== 数据库引擎 ====================

# 同步引擎
engine = None
SessionLocal = None

# 异步引擎
async_engine = None
AsyncSessionLocal = None

# Redis
_redis_client = None
_async_redis_client = None


def init_db():
    """初始化数据库连接（同步版本）"""
    global engine, SessionLocal
    
    engine = settings.create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=20,
    )
    SessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine
    )


def init_async_db():
    """初始化数据库连接（异步版本）"""
    global async_engine, AsyncSessionLocal
    
    async_engine = create_async_engine(
        settings.DATABASE_URL_ASYNC,
        pool_pre_ping=True,
        pool_size=10,
        max_overflow=20,
        echo=settings.DEBUG,
    )
    AsyncSessionLocal = async_sessionmaker(
        bind=async_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )


# ==================== 依赖注入 ====================

def get_db() -> Generator[Session, None, None]:
    """获取数据库会话（同步版本）"""
    if SessionLocal is None:
        init_db()
    
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


async def get_async_db() -> AsyncGenerator[AsyncSession, None]:
    """获取数据库会话（异步版本）"""
    if AsyncSessionLocal is None:
        init_async_db()
    
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


# ==================== Redis 连接 ====================

def get_redis() -> redis.Redis:
    """获取 Redis 客户端（同步版本）"""
    global _redis_client
    
    if _redis_client is None:
        _redis_client = redis.from_url(
            settings.REDIS_URL,
            decode_responses=True,
        )
    return _redis_client


async def get_async_redis() -> aioredis.Redis:
    """获取 Redis 客户端（异步版本）"""
    global _async_redis_client
    
    if _async_redis_client is None:
        _async_redis_client = aioredis.from_url(
            settings.REDIS_URL_ASYNC,
            decode_responses=True,
        )
    return _async_redis_client


# ==================== 数据模型 ====================

class User(Base):
    """用户"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True)
    nickname = Column(String(50), nullable=False)
    avatar_url = Column(String(500))
    hashed_password = Column(String(200))
    total_solved = Column(Integer, default=0)
    streak = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class Problem(Base):
    """题目"""
    __tablename__ = "problems"
    
    id = Column(Integer, primary_key=True, index=True)
    leetcode_id = Column(Integer, unique=True, index=True)
    title = Column(String(200), nullable=False, index=True)
    slug = Column(String(200), unique=True, index=True)
    difficulty = Column(String(20), nullable=False, index=True)  # easy, medium, hard
    description = Column(Text)
    examples = Column(Text)  # JSON string
    constraints = Column(Text)  # JSON string
    tags = Column(Text)      # JSON string
    templates = Column(Text)  # JSON string
    solutions = Column(Text)  # JSON string
    is_premium = Column(Boolean, default=False)
    frequency = Column(Float, default=0.0)
    acceptance_rate = Column(Float, default=0.0)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())


class Submission(Base):
    """提交记录"""
    __tablename__ = "submissions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    problem_id = Column(Integer, nullable=False, index=True)
    code = Column(Text)
    language = Column(String(50), nullable=False)
    status = Column(String(20), index=True)    # pending, accepted, wrong_answer, time_limit, memory_limit, runtime_error, compile_error
    runtime = Column(String(20))
    memory = Column(Integer)
    error_message = Column(Text)
    submitted_at = Column(DateTime, default=func.now(), index=True)


class UserProblem(Base):
    """用户解题记录"""
    __tablename__ = "user_problems"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    problem_id = Column(Integer, nullable=False, index=True)
    solved = Column(Boolean, default=False)
    attempts = Column(Integer, default=0)
    best_time = Column(Integer)  # ms
    best_memory = Column(Integer)  # KB
    first_solved_at = Column(DateTime)
    last_attempt_at = Column(DateTime)
    
    # 复合唯一索引
    __table_args__ = (
        {'mysql_unique_together': ('user_id', 'problem_id')},
    )


class DailyStat(Base):
    """每日统计"""
    __tablename__ = "daily_stats"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    date = Column(String(10), nullable=False, index=True)  # YYYY-MM-DD
    solved_count = Column(Integer, default=0)
    submission_count = Column(Integer, default=0)
    accepted_count = Column(Integer, default=0)
    accuracy_rate = Column(Float, default=0.0)
    total_time = Column(Integer, default=0)  # ms
    created_at = Column(DateTime, default=func.now())


class Session(Base):
    """用户会话"""
    __tablename__ = "sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(String(100), unique=True, nullable=False, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    interview_type = Column(String(50))  # behavioral, technical, coding
    problem_id = Column(Integer)
    status = Column(String(20), default="active")  # active, completed, expired
    started_at = Column(DateTime, default=func.now())
    ended_at = Column(DateTime)
    metadata = Column(Text)  # JSON string


# ==================== 表创建 ====================

def create_all_tables():
    """创建所有表（同步版本）"""
    if engine is None:
        init_db()
    Base.metadata.create_all(bind=engine)


async def create_all_tables_async():
    """创建所有表（异步版本）"""
    if async_engine is None:
        init_async_db()
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


def drop_all_tables():
    """删除所有表（同步版本）"""
    if engine is None:
        init_db()
    Base.metadata.drop_all(bind=engine)


async def drop_all_tables_async():
    """删除所有表（异步版本）"""
    if async_engine is None:
        init_async_db()
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
