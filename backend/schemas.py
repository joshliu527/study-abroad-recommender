from pydantic import BaseModel
from typing import Optional


class MatchRequest(BaseModel):
    gpa: float
    gpa_scale: str = "4.0"  # "4.0", "5.0", "percentage"
    school_tier: str  # "C9", "985", "211", "双非"
    toefl: Optional[int] = None
    ielts: Optional[float] = None
    gre: Optional[int] = None
    gre_submitted: bool = True
    sat: Optional[int] = None
    sat_submitted: bool = False
    act: Optional[int] = None
    act_submitted: bool = False
    gmat: Optional[int] = None
    gmat_submitted: bool = False
    major_category: Optional[str] = None
    annual_budget: Optional[float] = None  # 万元人民币/年
    research_count: int = 0
    internship_count: int = 0
    papers_count: int = 0
    competition_level: str = "无"  # "无", "校级", "省级", "国家级/国际级"
    target_country: Optional[str] = None


class ScoreBreakdown(BaseModel):
    gpa: float
    school_tier: float
    language: float
    exam: float
    soft_background: float
    budget: float
    major: float


class MatchResult(BaseModel):
    program_id: int
    program_name: str
    degree_level: str
    university_name: str
    country: str
    ranking: Optional[int] = None
    qs_ranking: Optional[int] = None
    usnews_ranking: Optional[int] = None
    match_score: float
    match_label: str  # "冲刺", "主申", "保底"
    score_breakdown: ScoreBreakdown
    normalized_gpa: float
    min_gpa: float
    gpa_surplus: float
    avg_admitted_gpa: Optional[float] = None
    avg_admitted_toefl: Optional[int] = None
    avg_admitted_gre: Optional[int] = None
    avg_admitted_ielts: Optional[float] = None
    acceptance_rate: Optional[float] = None
    tuition_per_year: Optional[float] = None
    total_tuition: Optional[float] = None
    scholarship_info: Optional[str] = None
    application_deadline: Optional[str] = None
    duration_years: Optional[float] = None
    min_toefl: Optional[int] = None
    min_ielts: Optional[float] = None
    require_gre: bool = False
    min_gre: Optional[int] = None
    min_sat: Optional[int] = None
    min_act: Optional[int] = None
    min_gmat: Optional[int] = None
    require_gmat: bool = False
    school_tier_requirement: str = "无限制"
    city: Optional[str] = None
    major_category: Optional[str] = None

    class Config:
        from_attributes = True


class MatchResponse(BaseModel):
    count: int
    results: list[MatchResult]
