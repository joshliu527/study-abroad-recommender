"""种子数据加载器 — 从 data/ 目录的 JSON 文件读取数据并写入数据库"""
import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DATA_DIR = os.path.dirname(os.path.abspath(__file__))


def load_json(filename):
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        print(f"Warning: {filename} not found, skipping")
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def seed_all(db):
    """加载所有 JSON 数据并写入数据库，返回统计信息"""
    from models import University, Program, AdmissionRequirement

    now = datetime.now(timezone.utc)
    stats = {"universities": 0, "programs": 0, "requirements": 0, "errors": []}

    # 清空旧数据
    db.query(AdmissionRequirement).delete()
    db.query(Program).delete()
    db.query(University).delete()

    # 加载大学数据
    unis = load_json("universities.json")
    if unis:
        for u in unis:
            try:
                db.add(University(**{k: v for k, v in u.items() if k != "id"}, id=u["id"], last_updated=now))
                stats["universities"] += 1
            except Exception as e:
                stats["errors"].append(f"University {u.get('name')}: {e}")
        db.flush()
        print(f"  Loaded {stats['universities']} universities")

    # 加载项目数据
    progs = load_json("programs.json")
    if progs:
        for p in progs:
            try:
                db.add(Program(**{k: v for k, v in p.items() if k != "id"}, id=p["id"], last_updated=now))
                stats["programs"] += 1
            except Exception as e:
                stats["errors"].append(f"Program {p.get('name')}: {e}")
        db.flush()
        print(f"  Loaded {stats['programs']} programs")

    # 加载录取要求
    reqs = load_json("requirements.json")
    if reqs:
        for r in reqs:
            try:
                db.add(AdmissionRequirement(
                    **{k: v for k, v in r.items() if k not in ("id",)},
                    last_updated=now
                ))
                stats["requirements"] += 1
            except Exception as e:
                stats["errors"].append(f"Requirement for program {r.get('program_id')}: {e}")
        db.flush()
        print(f"  Loaded {stats['requirements']} requirements")

    db.commit()
    print(f"\nSeed complete: {stats['universities']} unis, {stats['programs']} progs, {stats['requirements']} reqs")
    if stats["errors"]:
        print(f"Errors: {len(stats['errors'])}")
        for e in stats["errors"][:5]:
            print(f"  - {e}")

    return stats


if __name__ == "__main__":
    from database import engine, SessionLocal, Base
    from models import University, Program, AdmissionRequirement

    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_all(db)
    finally:
        db.close()
