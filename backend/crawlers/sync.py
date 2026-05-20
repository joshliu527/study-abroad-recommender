"""数据同步编排器 — 协调多个数据源，合并更新到数据库

数据来源优先级:
1. UnivFYI API (如果配置了 API Key) — 录取统计数据
2. QS 排名爬虫 — QS 排名
3. US News 排名爬虫 — US News 排名
4. 教育部涉外监管信息网 — 认可大学名单（真实性背书）

同步策略:
- 以 name_en 为匹配键，在数据库中查找已有大学
- 已有大学：更新排名、学费、录取统计数据
- 新大学：插入新记录
- 记录 source 和 last_updated 用于数据可信度追踪
"""

import os
import sys
import logging
from datetime import datetime, timezone
from typing import Optional

# 确保 backend 在 path 中
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import SessionLocal, engine, Base
from models import University, Program, AdmissionRequirement
from .base import BaseCrawler
from .qs_crawler import QSCrawler
from .usnews_crawler import USNewsCrawler
from .jsj_crawler import JSJCrawler
from .univfyi_client import UnivFYIClient

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("sync")


class DataSynchronizer:
    """数据同步编排器

    用法:
        syncer = DataSynchronizer()
        syncer.sync_all()               # 全量同步
        syncer.sync_rankings_only()     # 仅更新排名
        syncer.sync_jsj_list()          # 仅同步教育部认可名单
    """

    def __init__(self):
        Base.metadata.create_all(bind=engine)
        self.qs = QSCrawler()
        self.usnews = USNewsCrawler()
        self.jsj = JSJCrawler()
        self.univfyi = UnivFYIClient()

    # ===== 全量同步 =====

    def sync_all(self):
        """从所有数据源全量同步"""
        logger.info("=== Starting full data sync ===")

        stats = {"universities_added": 0, "universities_updated": 0, "programs_added": 0, "errors": 0}

        # 1. 先同步教育部认可名单（权威性最高）
        try:
            result = self.sync_jsj_list()
            stats["universities_added"] += result.get("added", 0)
        except Exception as e:
            logger.error(f"JSJ sync failed: {e}")
            stats["errors"] += 1

        # 2. 同步 QS 排名
        try:
            self.sync_rankings(source="qs")
        except Exception as e:
            logger.error(f"QS sync failed: {e}")
            stats["errors"] += 1

        # 3. 同步 US News 排名
        try:
            self.sync_rankings(source="usnews")
        except Exception as e:
            logger.error(f"US News sync failed: {e}")
            stats["errors"] += 1

        # 4. 同步 UnivFYI 录取数据
        try:
            result = self.sync_admission_data()
            stats["universities_updated"] += result.get("updated", 0)
            stats["programs_added"] += result.get("programs_added", 0)
        except Exception as e:
            logger.error(f"UnivFYI sync failed: {e}")
            stats["errors"] += 1

        logger.info(f"=== Sync complete: {stats} ===")
        return stats

    # ===== 排名同步 =====

    def sync_rankings(self, source: str = "qs"):
        """更新大学排名数据"""
        if source == "qs":
            crawler = self.qs
            key = "qs_ranking"
        elif source == "usnews":
            crawler = self.usnews
            key = "usnews_ranking"
        else:
            raise ValueError(f"Unknown source: {source}")

        logger.info(f"Syncing {source.upper()} rankings...")
        rankings = crawler.fetch_rankings(top_n=50)
        db = SessionLocal()
        updated = 0
        errors = []

        try:
            for item in rankings:
                try:
                    rank = item.get(key)
                    name_en = item.get("name_en", "")
                    country = item.get("country", "")
                    if not rank or not name_en:
                        continue

                    # 按英文名匹配大学
                    uni = db.query(University).filter(
                        University.name_en.ilike(f"%{name_en.split('(')[0].strip()}%")
                    ).first()

                    if not uni:
                        # 也尝试按中文名查找
                        uni = db.query(University).filter(
                            University.name.contains(name_en.split("(")[0].strip()[:10])
                        ).first()

                    if uni:
                        setattr(uni, key, rank)
                        if country and not uni.country:
                            pass  # 保留已有国籍信息
                        uni.source = source
                        uni.last_updated = datetime.now(timezone.utc)
                        updated += 1
                    else:
                        # 创建新大学记录
                        new_uni = University(
                            name=name_en,
                            name_en=name_en,
                            country=self._normalize_country(country),
                            source=source,
                            last_updated=datetime.now(timezone.utc),
                        )
                        setattr(new_uni, key, rank)
                        db.add(new_uni)
                        updated += 1
                except Exception as e:
                    errors.append(str(e))
                    continue

            db.commit()
            logger.info(f"  {source.upper()} rankings: {updated} universities updated")
        except Exception as e:
            db.rollback()
            logger.error(f"  {source.upper()} rankings sync failed: {e}")
        finally:
            db.close()

        return {"updated": updated, "errors": len(errors)}

    # ===== 教育部名单同步 =====

    def sync_jsj_list(self):
        """同步教育部涉外监管信息网认可大学名单"""
        logger.info("Syncing JSJ accredited university list...")
        universities = self.jsj.fetch_all()
        db = SessionLocal()
        added = 0

        try:
            for item in universities:
                name_en = item.get("name_en", "")
                name_cn = item.get("name_cn", "")
                if not name_en and not name_cn:
                    continue

                exists = db.query(University).filter(
                    (University.name_en == name_en) | (University.name_cn == name_cn)
                ).first()

                if not exists:
                    uni = University(
                        name=name_cn or name_en,
                        name_en=name_en,
                        name_cn=name_cn,
                        country=item.get("country", ""),
                        website=item.get("website", ""),
                        source=self.jsj.source,
                        last_updated=datetime.now(timezone.utc),
                    )
                    db.add(uni)
                    added += 1

            db.commit()
            logger.info(f"  JSJ: {added} new universities added")
        except Exception as e:
            db.rollback()
            logger.error(f"  JSJ sync failed: {e}")
        finally:
            db.close()

        return {"added": added}

    # ===== 录取数据同步 =====

    def sync_admission_data(self):
        """同步录取统计数据（来自 UnivFYI 或内置数据源）

        对已有大学：更新排名/学费/网站等大学级信息，并更新已有项目的录取要求。
        对无项目的大学：创建通用项目 + 录取要求。
        """
        logger.info("Syncing admission statistics...")
        data = self.univfyi.get_universities(limit=50)
        db = SessionLocal()
        updated = 0
        programs_added = 0
        reqs_updated = 0

        try:
            for item in data:
                name_en = item.get("name_en", "")
                if not name_en:
                    continue

                uni = db.query(University).filter(
                    University.name_en.ilike(f"%{name_en[:20]}%")
                ).first()

                if not uni:
                    continue

                # 更新大学级信息
                if item.get("qs_ranking"):
                    uni.qs_ranking = item["qs_ranking"]
                if item.get("usnews_ranking"):
                    uni.usnews_ranking = item["usnews_ranking"]
                if item.get("website"):
                    uni.website = item["website"]
                if item.get("city"):
                    uni.city = item["city"]
                if item.get("tuition_min"):
                    uni.tuition_min = item["tuition_min"]
                if item.get("tuition_max"):
                    uni.tuition_max = item["tuition_max"]
                uni.source = self.univfyi.source
                uni.last_updated = datetime.now(timezone.utc)
                updated += 1

                # 查找大学已有的项目
                existing_program = db.query(Program).filter(
                    Program.university_id == uni.id
                ).first()

                if existing_program:
                    # 更新已有项目的录取要求（补充 acceptance_rate, avg 数据）
                    req = db.query(AdmissionRequirement).filter(
                        AdmissionRequirement.program_id == existing_program.id
                    ).first()
                    if req:
                        if item.get("acceptance_rate"):
                            req.acceptance_rate = item["acceptance_rate"]
                        if item.get("avg_gpa"):
                            req.avg_admitted_gpa = item["avg_gpa"]
                        if item.get("avg_toefl"):
                            req.avg_admitted_toefl = item["avg_toefl"]
                        if item.get("avg_gre"):
                            req.avg_admitted_gre = item["avg_gre"]
                        req.source = self.univfyi.source
                        req.last_updated = datetime.now(timezone.utc)
                        reqs_updated += 1
                elif item.get("avg_gpa"):
                    # 大学没有项目 → 创建通用项目
                    program = Program(
                        university_id=uni.id,
                        name="General Graduate Program",
                        degree_level="硕士",
                        source=self.univfyi.source,
                        last_updated=datetime.now(timezone.utc),
                    )
                    db.add(program)
                    db.flush()

                    req = AdmissionRequirement(
                        program_id=program.id,
                        min_gpa=round(item["avg_gpa"] - 0.3, 1),
                        avg_admitted_gpa=item.get("avg_gpa"),
                        avg_admitted_toefl=item.get("avg_toefl"),
                        avg_admitted_gre=item.get("avg_gre"),
                        acceptance_rate=item.get("acceptance_rate"),
                        source=self.univfyi.source,
                        last_updated=datetime.now(timezone.utc),
                    )
                    db.add(req)
                    programs_added += 1

            db.commit()
            logger.info(f"  Admission data: {updated} unis updated, {reqs_updated} reqs updated, {programs_added} new programs")
        except Exception as e:
            db.rollback()
            logger.error(f"  Admission sync failed: {e}")
        finally:
            db.close()

        return {"updated": updated, "programs_added": programs_added, "reqs_updated": reqs_updated}

    @staticmethod
    def _normalize_country(country: str) -> str:
        """将各种国籍表达标准化为中文"""
        mapping = {
            "United States": "美国", "United Kingdom": "英国",
            "Canada": "加拿大", "Australia": "澳大利亚",
            "Singapore": "新加坡", "Japan": "日本",
            "South Korea": "韩国", "Germany": "德国",
            "France": "法国", "Switzerland": "瑞士",
            "Netherlands": "荷兰", "Hong Kong SAR": "中国香港",
            "China": "中国", "Belgium": "比利时",
            "Denmark": "丹麦", "Sweden": "瑞典",
        }
        return mapping.get(country, country)
