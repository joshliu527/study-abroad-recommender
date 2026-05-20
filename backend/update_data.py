#!/usr/bin/env python3
"""数据更新脚本 — 手动或定时触发，从多个数据源更新大学数据库

用法:
    # 全量更新（所有数据源）
    python update_data.py --full

    # 仅更新排名
    python update_data.py --rankings

    # 仅同步教育部认可名单
    python update_data.py --jsj

    # 仅更新录取统计数据
    python update_data.py --admission

    # 查看数据质量报告
    python update_data.py --report

    # 仅验证现有数据
    python update_data.py --validate

定时运行 (crontab / Windows Task Scheduler):
    # 每月 1 号凌晨 3 点运行全量更新
    # crontab: 0 3 1 * * cd /path/to/backend && python update_data.py --full
    # Windows: schtasks /create /tn "留学数据更新" /tr "python update_data.py --full" /sc monthly /d 1 /st 03:00

环境变量:
    UNIVFYI_API_KEY — UnivFYI API Key（可选，无 Key 时使用内置数据）
    LOG_LEVEL — 日志级别（默认 INFO）
"""

import os
import sys
import argparse
import logging
from datetime import datetime, timezone

# 确保 backend 在 path 中
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import SessionLocal, engine, Base
from models import University, Program, AdmissionRequirement
from crawlers.sync import DataSynchronizer

logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO")),
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger("update_data")


def ensure_tables():
    """确保所有新表结构已创建"""
    Base.metadata.create_all(bind=engine)


def run_full_update():
    """全量数据更新"""
    ensure_tables()
    syncer = DataSynchronizer()
    stats = syncer.sync_all()
    print("\n=== 全量更新完成 ===")
    print(f"  新增大学: {stats.get('universities_added', 0)}")
    print(f"  更新大学: {stats.get('universities_updated', 0)}")
    print(f"  新增项目: {stats.get('programs_added', 0)}")
    print(f"  错误数:   {stats.get('errors', 0)}")


def run_rankings_update():
    """仅更新排名数据"""
    ensure_tables()
    syncer = DataSynchronizer()
    syncer.sync_rankings(source="qs")
    syncer.sync_rankings(source="usnews")


def run_jsj_update():
    """仅同步教育部认可名单"""
    ensure_tables()
    syncer = DataSynchronizer()
    syncer.sync_jsj_list()


def run_admission_update():
    """仅更新录取统计数据"""
    ensure_tables()
    syncer = DataSynchronizer()
    syncer.sync_admission_data()


def run_report():
    """输出数据质量报告"""
    ensure_tables()
    db = SessionLocal()

    try:
        total_unis = db.query(University).count()
        total_programs = db.query(Program).count()
        total_reqs = db.query(AdmissionRequirement).count()

        # 按数据来源统计
        from sqlalchemy import func
        uni_sources = db.query(University.source, func.count(University.id)).group_by(University.source).all()
        prog_sources = db.query(Program.source, func.count(Program.id)).group_by(Program.source).all()
        req_sources = db.query(AdmissionRequirement.source, func.count(AdmissionRequirement.id)).group_by(AdmissionRequirement.source).all()

        # 数据新鲜度
        stale_threshold = datetime.now(timezone.utc).replace(month=datetime.now(timezone.utc).month - 3)
        stale_unis = db.query(University).filter(University.last_updated < stale_threshold).count()

        # 完整度检查
        unis_with_rank = db.query(University).filter(
            (University.qs_ranking.isnot(None)) | (University.usnews_ranking.isnot(None))
        ).count()
        unis_with_tuition = db.query(University).filter(University.tuition_min.isnot(None)).count()
        reqs_with_avg = db.query(AdmissionRequirement).filter(AdmissionRequirement.avg_admitted_gpa.isnot(None)).count()

        print("\n===== 数据质量报告 =====")
        print(f"生成时间: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}")
        print()
        print(f"大学总数:     {total_unis}")
        print(f"项目总数:     {total_programs}")
        print(f"录取数据条数: {total_reqs}")
        print()
        print("--- 数据来源分布 ---")
        print(f"大学: {dict(uni_sources)}")
        print(f"项目: {dict(prog_sources)}")
        print(f"录取: {dict(req_sources)}")
        print()
        print("--- 数据完整度 ---")
        print(f"有排名数据的大学: {unis_with_rank}/{total_unis} ({100*unis_with_rank//max(total_unis,1)}%)")
        print(f"有学费数据的大学: {unis_with_tuition}/{total_unis} ({100*unis_with_tuition//max(total_unis,1)}%)")
        print(f"有历史均分的项目: {reqs_with_avg}/{total_reqs} ({100*reqs_with_avg//max(total_reqs,1)}%)")
        print()
        print(f"--- 数据新鲜度 ---")
        print(f"超过3个月未更新的大学: {stale_unis}")
        print(f"数据可信度: {'良好' if stale_unis < total_unis * 0.3 else '需更新'}")
    finally:
        db.close()


def run_validate():
    """验证数据一致性"""
    db = SessionLocal()
    issues = []

    try:
        # 检查孤儿记录
        orphan_programs = db.query(Program).filter(
            ~Program.university_id.in_(db.query(University.id))
        ).count()
        if orphan_programs:
            issues.append(f"{orphan_programs} 个项目缺少关联大学")

        orphan_reqs = db.query(AdmissionRequirement).filter(
            ~AdmissionRequirement.program_id.in_(db.query(Program.id))
        ).count()
        if orphan_reqs:
            issues.append(f"{orphan_reqs} 条录取要求缺少关联项目")

        # 检查异常数值
        bad_gpa = db.query(AdmissionRequirement).filter(
            AdmissionRequirement.min_gpa > 4.0
        ).count()
        if bad_gpa:
            issues.append(f"{bad_gpa} 条记录的最低 GPA > 4.0（异常）")

        bad_acc_rate = db.query(AdmissionRequirement).filter(
            AdmissionRequirement.acceptance_rate > 1.0
        ).count()
        if bad_acc_rate:
            issues.append(f"{bad_acc_rate} 条记录的录取率 > 1.0（异常）")

        # 检查缺少来源标记
        no_source = db.query(University).filter(University.source.is_(None)).count()
        if no_source:
            issues.append(f"{no_source} 所大学缺少数据来源标记")

        print("\n===== 数据验证报告 =====")
        if issues:
            print(f"发现 {len(issues)} 个问题:")
            for i in issues:
                print(f"  - {i}")
        else:
            print("数据验证通过，未发现异常。")
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser(description="留学选校系统数据更新工具")
    parser.add_argument("--full", action="store_true", help="全量更新（所有数据源）")
    parser.add_argument("--rankings", action="store_true", help="仅更新 QS + US News 排名")
    parser.add_argument("--jsj", action="store_true", help="仅同步教育部认可名单")
    parser.add_argument("--admission", action="store_true", help="仅更新录取统计数据")
    parser.add_argument("--report", action="store_true", help="输出数据质量报告")
    parser.add_argument("--validate", action="store_true", help="验证数据一致性")

    args = parser.parse_args()

    if any([args.full, args.rankings, args.jsj, args.admission, args.report, args.validate]):
        if args.full:
            run_full_update()
        if args.rankings:
            run_rankings_update()
        if args.jsj:
            run_jsj_update()
        if args.admission:
            run_admission_update()
        if args.report:
            run_report()
        if args.validate:
            run_validate()
    else:
        # 默认：输出报告
        run_report()


if __name__ == "__main__":
    main()
