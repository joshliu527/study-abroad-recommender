import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func, or_
from typing import Optional

from database import engine, get_db, Base, SessionLocal
from models import University, Program, AdmissionRequirement
from schemas import MatchRequest, MatchResult, ScoreBreakdown
from services.matcher import normalize_gpa, hard_filter, calculate_match


def seed_database():
    """Auto-seed from JSON data if database is empty"""
    from data.seed_loader import seed_all
    db = SessionLocal()
    try:
        count = db.query(University).count()
        if count == 0:
            stats = seed_all(db)
            db.commit()
            print(f"Database seeded: {stats}")
        else:
            print(f"Database already has {count} universities, skipping seed")
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    seed_database()
    yield


app = FastAPI(title="留学选校推荐系统 v2", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/match")
def match(request: MatchRequest, db: Session = Depends(get_db)):
    # Step 1: GPA 归一化
    normalized_gpa = normalize_gpa(request.gpa, request.gpa_scale)

    # Step 2: 构建 user dict 供评分服务使用
    user = {
        "gpa": request.gpa,
        "normalized_gpa": normalized_gpa,
        "gpa_scale": request.gpa_scale,
        "school_tier": request.school_tier,
        "toefl": request.toefl,
        "ielts": request.ielts,
        "gre": request.gre,
        "gre_submitted": request.gre_submitted,
        "sat": request.sat,
        "sat_submitted": request.sat_submitted,
        "act": request.act,
        "act_submitted": request.act_submitted,
        "gmat": request.gmat,
        "gmat_submitted": request.gmat_submitted,
        "major_category": request.major_category,
        "annual_budget": request.annual_budget,
        "research_count": request.research_count,
        "internship_count": request.internship_count,
        "papers_count": request.papers_count,
        "competition_level": request.competition_level,
    }

    # Step 3: 查询项目
    query = (
        db.query(Program)
        .options(joinedload(Program.university), joinedload(Program.admission_requirement))
        .join(AdmissionRequirement)
    )

    if request.target_country and request.target_country != "不限":
        query = query.join(University).filter(University.country == request.target_country)

    programs = query.all()

    # Step 4: 硬性过滤 + 评分
    results = []
    for p in programs:
        req = p.admission_requirement
        if req is None:
            continue

        if not hard_filter(user, p, req):
            continue

        # 评分
        match = calculate_match(user, p, req)
        total_cost = (p.tuition_per_year * p.duration_years) if p.tuition_per_year else None

        results.append({
            "program_id": p.id,
            "program_name": p.name,
            "degree_level": p.degree_level,
            "university_name": p.university.name,
            "country": p.university.country,
            "ranking": p.university.ranking,
            "qs_ranking": p.university.qs_ranking,
            "usnews_ranking": p.university.usnews_ranking,
            "city": p.university.city,
            "match_score": match["match_score"],
            "match_label": match["match_label"],
            "score_breakdown": match["score_breakdown"],
            "normalized_gpa": match["normalized_gpa"],
            "min_gpa": req.min_gpa,
            "gpa_surplus": round(match["normalized_gpa"] - req.min_gpa, 2),
            "avg_admitted_gpa": req.avg_admitted_gpa,
            "avg_admitted_toefl": req.avg_admitted_toefl,
            "avg_admitted_ielts": req.avg_admitted_ielts,
            "avg_admitted_gre": req.avg_admitted_gre,
            "acceptance_rate": req.acceptance_rate,
            "tuition_per_year": p.tuition_per_year,
            "total_tuition": total_cost,
            "scholarship_info": p.scholarship_info,
            "application_deadline": p.application_deadline,
            "duration_years": p.duration_years,
            "min_toefl": req.min_toefl,
            "min_ielts": req.min_ielts,
            "require_gre": req.require_gre,
            "min_gre": req.min_gre,
            "min_sat": req.min_sat,
            "min_act": req.min_act,
            "min_gmat": req.min_gmat,
            "require_gmat": req.require_gmat,
            "school_tier_requirement": req.school_tier_requirement,
            "major_category": p.major_category,
        })

    # Step 5: 按匹配度排序
    results.sort(key=lambda x: x["match_score"], reverse=True)

    return {"count": len(results), "results": results}


@app.get("/universities/browse")
def browse_universities(
    db: Session = Depends(get_db),
    country: Optional[str] = Query(None, description="国家，逗号分隔多选"),
    region: Optional[str] = Query(None, description="地区: 北美/欧洲/亚洲/大洋洲"),
    major: Optional[str] = Query(None, description="专业: CS/EE/Data Science/Business"),
    ranking_min: Optional[int] = Query(None, description="QS排名下限"),
    ranking_max: Optional[int] = Query(None, description="QS排名上限"),
    tuition_max: Optional[float] = Query(None, description="学费上限(万/年)"),
    search: Optional[str] = Query(None, description="搜索关键词"),
    sort: str = Query("qs_ranking", description="排序: qs_ranking, name, tuition, country"),
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页条数"),
):
    query = db.query(University)

    # 国家筛选
    if country:
        countries = [c.strip() for c in country.split(",")]
        query = query.filter(University.country.in_(countries))

    # 地区筛选
    if region:
        query = query.filter(University.region == region)

    # 专业筛选 (有该专业项目的大学)
    if major:
        uni_ids = (
            db.query(Program.university_id)
            .filter(Program.major_category == major)
            .distinct()
            .subquery()
        )
        query = query.filter(University.id.in_(uni_ids))

    # 排名筛选
    if ranking_min is not None:
        query = query.filter(University.qs_ranking >= ranking_min)
    if ranking_max is not None:
        query = query.filter(University.qs_ranking <= ranking_max)

    # 学费筛选
    if tuition_max is not None:
        query = query.filter(University.tuition_min <= tuition_max)

    # 搜索
    if search:
        query = query.filter(
            or_(
                University.name.contains(search),
                University.name_en.ilike(f"%{search}%"),
                University.city.contains(search),
                University.country.contains(search),
            )
        )

    # 总数
    total = query.count()

    # 排序
    sort_map = {
        "qs_ranking": University.qs_ranking.asc().nulls_last(),
        "name": University.name.asc(),
        "tuition": University.tuition_min.asc().nulls_last(),
        "country": University.country.asc(),
    }
    query = query.order_by(sort_map.get(sort, University.qs_ranking.asc().nulls_last()))

    # 分页
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": max(1, (total + page_size - 1) // page_size),
        "items": [
            {
                "id": u.id,
                "name": u.name,
                "name_en": u.name_en,
                "country": u.country,
                "country_en": u.country_en,
                "region": u.region,
                "city": u.city,
                "type": u.type,
                "qs_ranking": u.qs_ranking,
                "usnews_ranking": u.usnews_ranking,
                "tuition_min": u.tuition_min,
                "tuition_max": u.tuition_max,
                "website": u.website,
                "description": u.description,
                "tags": u.tags,
                "source": u.source,
            }
            for u in items
        ],
    }


@app.get("/universities/{uni_id}")
def get_university_detail(uni_id: int, db: Session = Depends(get_db)):
    uni = db.query(University).filter(University.id == uni_id).first()
    if not uni:
        return {"error": "University not found"}

    programs = (
        db.query(Program)
        .options(joinedload(Program.admission_requirement))
        .filter(Program.university_id == uni_id)
        .all()
    )

    return {
        "id": uni.id,
        "name": uni.name,
        "name_en": uni.name_en,
        "name_cn": uni.name_cn,
        "country": uni.country,
        "country_en": uni.country_en,
        "region": uni.region,
        "city": uni.city,
        "type": uni.type,
        "qs_ranking": uni.qs_ranking,
        "usnews_ranking": uni.usnews_ranking,
        "tuition_min": uni.tuition_min,
        "tuition_max": uni.tuition_max,
        "website": uni.website,
        "description": uni.description,
        "tags": uni.tags,
        "source": uni.source,
        "programs": [
            {
                "id": p.id,
                "name": p.name,
                "degree_level": p.degree_level,
                "major_category": p.major_category,
                "sub_category": p.sub_category,
                "tuition_per_year": p.tuition_per_year,
                "duration_years": p.duration_years,
                "scholarship_info": p.scholarship_info,
                "application_deadline": p.application_deadline,
                "language_of_instruction": p.language_of_instruction,
                "program_url": p.program_url,
                "admission_requirement": {
                    "min_gpa": p.admission_requirement.min_gpa,
                    "min_toefl": p.admission_requirement.min_toefl,
                    "min_ielts": p.admission_requirement.min_ielts,
                    "require_gre": p.admission_requirement.require_gre,
                    "min_gre": p.admission_requirement.min_gre,
                    "require_gmat": p.admission_requirement.require_gmat,
                    "min_gmat": p.admission_requirement.min_gmat,
                    "school_tier_requirement": p.admission_requirement.school_tier_requirement,
                    "acceptance_rate": p.admission_requirement.acceptance_rate,
                    "avg_admitted_gpa": p.admission_requirement.avg_admitted_gpa,
                    "avg_admitted_toefl": p.admission_requirement.avg_admitted_toefl,
                    "avg_admitted_ielts": p.admission_requirement.avg_admitted_ielts,
                    "avg_admitted_gre": p.admission_requirement.avg_admitted_gre,
                    "notes": p.admission_requirement.notes,
                } if p.admission_requirement else None,
            }
            for p in programs
        ],
    }


@app.get("/programs/browse")
def browse_programs(
    db: Session = Depends(get_db),
    country: Optional[str] = Query(None),
    major: Optional[str] = Query(None),
    degree: str = Query("硕士"),
    tuition_max: Optional[float] = Query(None),
    require_gre: Optional[bool] = Query(None),
    sort: str = Query("university_rank"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
):
    query = (
        db.query(Program)
        .options(joinedload(Program.university), joinedload(Program.admission_requirement))
        .join(University)
    )

    if country:
        countries = [c.strip() for c in country.split(",")]
        query = query.filter(University.country.in_(countries))
    if major:
        query = query.filter(Program.major_category == major)
    if degree:
        query = query.filter(Program.degree_level == degree)
    if tuition_max is not None:
        query = query.filter(Program.tuition_per_year <= tuition_max)
    if require_gre is not None:
        query = query.join(AdmissionRequirement)
        query = query.filter(AdmissionRequirement.require_gre == require_gre)

    total = query.count()

    sort_map = {
        "university_rank": University.qs_ranking.asc().nulls_last(),
        "tuition": Program.tuition_per_year.asc().nulls_last(),
        "duration": Program.duration_years.asc(),
    }
    query = query.order_by(sort_map.get(sort, University.qs_ranking.asc().nulls_last()))

    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": max(1, (total + page_size - 1) // page_size),
        "items": [
            {
                "id": p.id,
                "university_name": p.university.name,
                "university_id": p.university.id,
                "program_name": p.name,
                "degree_level": p.degree_level,
                "major_category": p.major_category,
                "sub_category": p.sub_category,
                "country": p.university.country,
                "city": p.university.city,
                "qs_ranking": p.university.qs_ranking,
                "tuition_per_year": p.tuition_per_year,
                "duration_years": p.duration_years,
                "application_deadline": p.application_deadline,
                "language_of_instruction": p.language_of_instruction,
                "acceptance_rate": p.admission_requirement.acceptance_rate if p.admission_requirement else None,
                "min_gpa": p.admission_requirement.min_gpa if p.admission_requirement else None,
                "min_toefl": p.admission_requirement.min_toefl if p.admission_requirement else None,
                "min_ielts": p.admission_requirement.min_ielts if p.admission_requirement else None,
            }
            for p in items
        ],
    }


@app.get("/countries")
def get_countries(db: Session = Depends(get_db)):
    """返回所有国家/地区及其大学数量"""
    rows = (
        db.query(University.country, University.country_en, University.region, func.count(University.id))
        .group_by(University.country)
        .order_by(func.count(University.id).desc())
        .all()
    )
    return [
        {"country": r[0], "country_en": r[1], "region": r[2], "count": r[3]}
        for r in rows
    ]


@app.get("/majors")
def get_majors(db: Session = Depends(get_db)):
    """返回所有专业分类及其项目数量"""
    rows = (
        db.query(Program.major_category, func.count(Program.id))
        .group_by(Program.major_category)
        .order_by(func.count(Program.id).desc())
        .all()
    )
    return [
        {"major": r[0], "count": r[1]}
        for r in rows
    ]


@app.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    """返回数据库统计信息"""
    return {
        "universities": db.query(University).count(),
        "programs": db.query(Program).count(),
        "requirements": db.query(AdmissionRequirement).count(),
        "countries": db.query(University.country).distinct().count(),
        "majors": db.query(Program.major_category).distinct().count(),
        "with_acceptance_rate": db.query(AdmissionRequirement).filter(
            AdmissionRequirement.acceptance_rate.isnot(None)
        ).count(),
    }


@app.get("/")
def root():
    return {"message": "留学选校推荐系统 API v2"}
