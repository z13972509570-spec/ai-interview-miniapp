"""数据库初始化脚本"""
import json
import os
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.db import Base, User, Problem, Submission, UserProblem, DailyStat
from config import settings


def init_database(drop_existing: bool = False):
    """初始化数据库"""
    print("=" * 50)
    print("开始初始化数据库...")
    print("=" * 50)

    # 创建数据库引擎
    engine = create_engine(settings.DATABASE_URL)
    
    if drop_existing:
        print("⚠️  删除现有表...")
        Base.metadata.drop_all(engine)
        print("✓ 已删除所有表")
    
    # 创建所有表
    print("📋 创建数据表...")
    Base.metadata.create_all(engine)
    print("✓ 数据表创建完成")
    
    # 创建会话
    Session = sessionmaker(bind=engine)
    session = Session()
    
    try:
        # 导入题库数据
        load_problems(session)
        
        # 创建默认用户
        create_default_user(session)
        
        # 提交更改
        session.commit()
        print("=" * 50)
        print("✅ 数据库初始化完成！")
        print("=" * 50)
        
    except Exception as e:
        session.rollback()
        print(f"❌ 错误: {e}")
        raise
    finally:
        session.close()


def load_problems(session):
    """加载 LeetCode 题目数据"""
    problems_file = project_root / "problems" / "leetcode_hot_100.json"
    
    if not problems_file.exists():
        print(f"⚠️  题库文件不存在: {problems_file}")
        return
    
    print(f"📚 加载题库数据: {problems_file}")
    
    with open(problems_file, 'r', encoding='utf-8') as f:
        problems_data = json.load(f)
    
    # 检查是否已存在题目
    existing_count = session.query(Problem).count()
    if existing_count > 0:
        print(f"数据库已有 {existing_count} 道题目，跳过导入")
        return
    
    print(f"📝 正在导入 {len(problems_data)} 道题目...")
    
    for problem_data in problems_data:
        problem = Problem(
            id=problem_data['id'],
            title=problem_data['title'],
            difficulty=problem_data['difficulty'],
            description=problem_data['description'],
            examples=json.dumps(problem_data['examples'], ensure_ascii=False),
            tags=json.dumps(problem_data['tags'], ensure_ascii=False),
            templates=json.dumps(problem_data.get('templates', {}), ensure_ascii=False)
        )
        session.add(problem)
    
    print(f"✓ 成功导入 {len(problems_data)} 道题目")


def create_default_user(session):
    """创建默认用户"""
    existing_user = session.query(User).filter_by(id=1).first()
    
    if existing_user:
        print("✓ 默认用户已存在")
        return
    
    default_user = User(
        id=1,
        nickname="刷题新手",
        avatar_url="",
        total_solved=0,
        streak=0
    )
    session.add(default_user)
    print("✓ 创建默认用户")


def import_problems():
    """单独导入题库数据的命令"""
    engine = create_engine(settings.DATABASE_URL)
    Session = sessionmaker(bind=engine)
    session = Session()
    
    try:
        load_problems(session)
        session.commit()
        print("✅ 题库导入完成！")
    except Exception as e:
        session.rollback()
        print(f"❌ 导入失败: {e}")
    finally:
        session.close()


def reset_database():
    """重置数据库（删除所有数据并重新初始化）"""
    init_database(drop_existing=True)


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="数据库初始化工具")
    parser.add_argument("--reset", action="store_true", help="重置数据库")
    parser.add_argument("--import", action="store_true", help="仅导入题库")
    
    args = parser.parse_args()
    
    if args.reset:
        reset_database()
    elif args.import:
        import_problems()
    else:
        init_database()