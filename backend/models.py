from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship

from database import Base


def utcnow():
    return datetime.now(timezone.utc)


class University(Base):
    """大学 — 从 API / 爬虫 / 手动录入获取"""
    __tablename__ = "universities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)                    # 显示用名（中文优先）
    name_en = Column(String)                                  # 英文名
    name_cn = Column(String)                                  # 中文名
    country = Column(String, nullable=False)
    ranking = Column(Integer)                                 # 综合排名（兼容旧字段）
    qs_ranking = Column(Integer)                              # QS 世界排名
    usnews_ranking = Column(Integer)                          # US News 排名
    city = Column(String(100))
    website = Column(String(200))
    tuition_min = Column(Float)                               # 最低学费（万元人民币/年）
    tuition_max = Column(Float)                               # 最高学费（万元人民币/年）
    deadline = Column(String(50))                             # 通用截止日期
    country_en = Column(String)                               # 国家英文名
    region = Column(String(20))                               # 地区: 北美/欧洲/亚洲/大洋洲
    type = Column(String(20))                                 # public / private
    description = Column(Text)                                # 学校简介
    tags = Column(String)                                     # 特色标签，逗号分隔
    logo_url = Column(String(200))                            # 校徽图片 URL
    source = Column(String(20), default="manual")             # api / crawler / manual
    last_updated = Column(DateTime, default=utcnow)           # 数据最后更新时间

    programs = relationship("Program", back_populates="university")


class Program(Base):
    """项目 — 一所大学下的具体学位项目"""
    __tablename__ = "programs"

    id = Column(Integer, primary_key=True, index=True)
    university_id = Column(Integer, ForeignKey("universities.id"), nullable=False)
    name = Column(String, nullable=False)
    degree_level = Column(String, nullable=False)
    major_category = Column(String(50))
    tuition_per_year = Column(Float)                          # 万元人民币/年
    scholarship_info = Column(Text)
    application_deadline = Column(String(50))
    duration_years = Column(Float, default=2.0)
    season = Column(String(20), default="Fall")
    sub_category = Column(String(50))                        # 细分方向：AI/软件工程/金融等
    language_of_instruction = Column(String(20), default="English")
    application_fee = Column(Float)                          # 申请费（人民币）
    program_url = Column(String(300))                        # 项目官方链接
    source = Column(String(20), default="manual")
    last_updated = Column(DateTime, default=utcnow)

    university = relationship("University", back_populates="programs")
    admission_requirement = relationship(
        "AdmissionRequirement", back_populates="program", uselist=False
    )


class AdmissionRequirement(Base):
    """录取统计数据 — 最低要求 + 历史平均 + 录取率"""
    __tablename__ = "admission_requirements"

    id = Column(Integer, primary_key=True, index=True)
    program_id = Column(Integer, ForeignKey("programs.id"), nullable=False, unique=True)
    min_gpa = Column(Float, nullable=False)
    min_toefl = Column(Integer, nullable=True)
    min_ielts = Column(Float, nullable=True)
    require_gre = Column(Boolean, default=False)
    min_gre = Column(Integer, nullable=True)
    school_tier_requirement = Column(String, default="无限制")
    avg_admitted_gpa = Column(Float)
    avg_admitted_toefl = Column(Integer)
    avg_admitted_ielts = Column(Float)
    avg_admitted_gre = Column(Integer)
    acceptance_rate = Column(Float)                           # 录取率 0.0-1.0
    min_sat = Column(Integer)
    min_act = Column(Integer)
    min_gmat = Column(Integer)
    require_gmat = Column(Boolean, default=False)
    work_experience_years = Column(Float, default=0)         # 要求工作年限
    prerequisite_courses = Column(Text)                      # 先修课程要求
    notes = Column(Text)
    source = Column(String(20), default="manual")             # api / crawler / manual
    last_updated = Column(DateTime, default=utcnow)

    program = relationship("Program", back_populates="admission_requirement")
