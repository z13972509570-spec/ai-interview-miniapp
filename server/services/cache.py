"""Redis 缓存服务"""
import json
from typing import Any, Optional, Union
import redis.asyncio as aioredis
import redis

from config import settings


class CacheService:
    """缓存服务"""
    
    def __init__(self):
        self._redis: Optional[redis.Redis] = None
        self._async_redis: Optional[aioredis.Redis] = None
        self.default_ttl = settings.CACHE_TTL
    
    # ==================== 同步方法 ====================
    
    @property
    def redis(self) -> redis.Redis:
        """获取同步 Redis 客户端"""
        if self._redis is None:
            self._redis = redis.from_url(
                settings.REDIS_URL,
                decode_responses=True,
            )
        return self._redis
    
    def get(self, key: str) -> Optional[str]:
        """获取缓存值"""
        return self.redis.get(key)
    
    def set(self, key: str, value: str, ttl: Optional[int] = None) -> bool:
        """设置缓存值"""
        ttl = ttl or self.default_ttl
        return self.redis.setex(key, ttl, value)
    
    def delete(self, key: str) -> bool:
        """删除缓存"""
        return bool(self.redis.delete(key))
    
    def exists(self, key: str) -> bool:
        """检查键是否存在"""
        return bool(self.redis.exists(key))
    
    def get_json(self, key: str) -> Optional[Any]:
        """获取 JSON 缓存"""
        value = self.get(key)
        if value:
            try:
                return json.loads(value)
            except json.JSONDecodeError:
                return None
        return None
    
    def set_json(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """设置 JSON 缓存"""
        try:
            json_str = json.dumps(value, ensure_ascii=False)
            return self.set(key, json_str, ttl)
        except (TypeError, ValueError):
            return False
    
    def incr(self, key: str, amount: int = 1) -> int:
        """递增"""
        return self.redis.incrby(key, amount)
    
    def expire(self, key: str, ttl: int) -> bool:
        """设置过期时间"""
        return self.redis.expire(key, ttl)
    
    def keys(self, pattern: str) -> list:
        """查找匹配的键"""
        return list(self.redis.scan_iter(match=pattern))
    
    def delete_pattern(self, pattern: str) -> int:
        """删除匹配模式的所有键"""
        keys = self.keys(pattern)
        if keys:
            return self.redis.delete(*keys)
        return 0
    
    # ==================== 异步方法 ====================
    
    @property
    async def async_redis(self) -> aioredis.Redis:
        """获取异步 Redis 客户端"""
        if self._async_redis is None:
            self._async_redis = aioredis.from_url(
                settings.REDIS_URL_ASYNC,
                decode_responses=True,
            )
        return self._async_redis
    
    async def get_async(self, key: str) -> Optional[str]:
        """异步获取缓存值"""
        client = await self.async_redis
        return await client.get(key)
    
    async def set_async(self, key: str, value: str, ttl: Optional[int] = None) -> bool:
        """异步设置缓存值"""
        client = await self.async_redis
        ttl = ttl or self.default_ttl
        return await client.setex(key, ttl, value)
    
    async def delete_async(self, key: str) -> bool:
        """异步删除缓存"""
        client = await self.async_redis
        return bool(await client.delete(key))
    
    async def exists_async(self, key: str) -> bool:
        """异步检查键是否存在"""
        client = await self.async_redis
        return bool(await client.exists(key))
    
    async def get_json_async(self, key: str) -> Optional[Any]:
        """异步获取 JSON 缓存"""
        value = await self.get_async(key)
        if value:
            try:
                return json.loads(value)
            except json.JSONDecodeError:
                return None
        return None
    
    async def set_json_async(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """异步设置 JSON 缓存"""
        try:
            json_str = json.dumps(value, ensure_ascii=False)
            return await self.set_async(key, json_str, ttl)
        except (TypeError, ValueError):
            return False
    
    async def incr_async(self, key: str, amount: int = 1) -> int:
        """异步递增"""
        client = await self.async_redis
        return await client.incrby(key, amount)
    
    async def expire_async(self, key: str, ttl: int) -> bool:
        """异步设置过期时间"""
        client = await self.async_redis
        return await client.expire(key, ttl)
    
    async def keys_async(self, pattern: str) -> list:
        """异步查找匹配的键"""
        client = await self.async_redis
        return [k async for k in client.scan_iter(match=pattern)]
    
    async def delete_pattern_async(self, pattern: str) -> int:
        """异步删除匹配模式的所有键"""
        keys = await self.keys_async(pattern)
        if keys:
            client = await self.async_redis
            return await client.delete(*keys)
        return 0


# ==================== 缓存键前缀 ====================

class CacheKeys:
    """缓存键常量"""
    
    # 题目相关
    PROBLEM = "problem:{id}"
    PROBLEMS_LIST = "problems:list"
    PROBLEMS_LIST_BY_DIFFICULTY = "problems:list:{difficulty}"
    PROBLEMS_LIST_BY_TAG = "problems:list:tag:{tag}"
    PROBLEM_COUNT = "problems:count"
    
    # 用户相关
    USER = "user:{id}"
    USER_BY_USERNAME = "user:username:{username}"
    USER_STATS = "user:{id}:stats"
    
    # 会话相关
    SESSION = "session:{session_id}"
    SESSION_DATA = "session:{session_id}:data"
    
    # 每日一题
    DAILY_PROBLEM = "daily:problem:{date}"
    DAILY_PROBLEM_SALT = "daily:problem:salt"
    
    # 排行榜
    LEADERBOARD = "leaderboard"
    LEADERBOARD_WEEKLY = "leaderboard:weekly"
    
    # 统计
    STATS_TODAY = "stats:today"
    STATS_GLOBAL = "stats:global"


# 全局缓存实例
cache = CacheService()


# ==================== 便捷函数 ====================

async def get_problem_cache(problem_id: int) -> Optional[dict]:
    """获取题目缓存"""
    key = CacheKeys.PROBLEM.format(id=problem_id)
    return await cache.get_json_async(key)


async def set_problem_cache(problem_id: int, data: dict, ttl: int = 300) -> bool:
    """设置题目缓存"""
    key = CacheKeys.PROBLEM.format(id=problem_id)
    return await cache.set_json_async(key, data, ttl)


async def invalidate_problem_cache(problem_id: Optional[int] = None):
    """清除题目缓存"""
    if problem_id:
        key = CacheKeys.PROBLEM.format(id=problem_id)
        await cache.delete_async(key)
    # 清除列表缓存
    await cache.delete_pattern_async("problems:list*")


async def get_session_cache(session_id: str) -> Optional[dict]:
    """获取会话缓存"""
    key = CacheKeys.SESSION.format(session_id=session_id)
    return await cache.get_json_async(key)


async def set_session_cache(session_id: str, data: dict, ttl: int = 3600) -> bool:
    """设置会话缓存"""
    key = CacheKeys.SESSION.format(session_id=session_id)
    return await cache.set_json_async(key, data, ttl)


async def invalidate_session_cache(session_id: str):
    """清除会话缓存"""
    key = CacheKeys.SESSION.format(session_id=session_id)
    await cache.delete_async(key)
