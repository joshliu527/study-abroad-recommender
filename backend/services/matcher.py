"""留学选校匹配评分算法

总分 100 分，分 6 个维度加权计算。
"""

# 学校层级权重映射
TIER_HIERARCHY = {"C9": 4, "985": 3, "211": 2, "双非": 1, "无限制": 0}

# 专业关联映射（用于专业匹配评分）
RELATED_MAJORS = {
    "CS": ["CS", "Data Science", "AI/ML", "Software Engineering"],
    "EE": ["EE", "CS", "Data Science"],
    "Business": ["Business", "Finance", "Economics"],
    "Data Science": ["Data Science", "CS", "Statistics", "AI/ML"],
    "Liberal Arts": ["Liberal Arts", "Education", "Law", "Public Policy"],
    "Art": ["Art", "Design", "Architecture", "Media"],
    "Medicine": ["Medicine", "Biology", "Public Health"],
    "Law": ["Law", "Public Policy", "International Relations"],
}

# 竞赛奖项分值
COMPETITION_SCORES = {"无": 0, "校级": 1, "省级": 2, "国家级/国际级": 3}


def normalize_gpa(gpa: float, scale: str) -> float:
    """将不同 GPA 类型归一化为 4.0 分制"""
    if scale == "5.0":
        return round(gpa * 4.0 / 5.0, 2)
    elif scale == "percentage":
        return round(gpa / 100.0 * 4.0, 2)
    else:
        return round(gpa, 2)


def meets_school_tier(user_tier: str, required_tier: str) -> bool:
    if required_tier == "无限制":
        return True
    return TIER_HIERARCHY.get(user_tier, 0) >= TIER_HIERARCHY.get(required_tier, 0)


def meets_language(user_toefl, user_ielts, req_toefl, req_ielts) -> bool:
    """硬性语言过滤：只需满足 TOEFL 或 IELTS 任一"""
    if req_toefl is None and req_ielts is None:
        return True
    ok = False
    if req_toefl is not None and user_toefl is not None and user_toefl >= req_toefl:
        ok = True
    if req_ielts is not None and user_ielts is not None and user_ielts >= req_ielts:
        ok = True
    return ok


def score_gpa(normalized_gpa: float, min_gpa: float) -> float:
    """GPA 匹配得分 (满分 25)"""
    surplus = normalized_gpa - min_gpa
    if surplus < -0.1:
        return 0  # 硬性不达标
    if surplus >= 0.5:
        return 25.0
    if surplus >= 0.3:
        return 22.0
    if surplus >= 0.1:
        return 18.0
    if surplus >= 0:
        return 14.0
    # -0.1 ~ 0 微弱偏差，给一半
    return 7.0


def score_language(user_toefl, user_ielts, req_toefl, req_ielts) -> float:
    """语言得分 (满分 15)"""
    if req_toefl is None and req_ielts is None:
        return 15.0

    best_surplus = 0
    if req_toefl is not None and user_toefl is not None:
        best_surplus = max(best_surplus, user_toefl - req_toefl)
    if req_ielts is not None and user_ielts is not None:
        # 把雅思余量换算成托福尺度 (0.5 雅思 ≈ 5 托福)
        best_surplus = max(best_surplus, (user_ielts - req_ielts) * 10)

    if best_surplus >= 10:
        return 15.0
    if best_surplus >= 5:
        return 12.0
    if best_surplus >= 0:
        return 9.0
    return 0


def score_exam(user, req) -> float:
    """考试得分 (满分 15)
    根据项目要求选择最相关的考试进行评分。
    """
    # 商科优先看 GMAT
    if req.require_gmat and req.min_gmat is not None:
        if user.get("gmat_submitted") and user.get("gmat") is not None:
            surplus = user["gmat"] - req.min_gmat
            if surplus >= 30:
                return 15.0
            if surplus >= 10:
                return 12.0
            if surplus >= 0:
                return 9.0
            return 3.0
        return 0

    # 本科项目看 SAT/ACT
    has_sat = user.get("sat_submitted") and user.get("sat") is not None
    has_act = user.get("act_submitted") and user.get("act") is not None

    if req.min_sat is not None or req.min_act is not None:
        best_score = 0
        if has_sat and req.min_sat is not None:
            sur = user["sat"] - req.min_sat
            best_score = max(best_score, min(15.0, max(0, sur / 10)))
        if has_act and req.min_act is not None:
            sur = user["act"] - req.min_act
            best_score = max(best_score, min(15.0, max(0, sur * 3)))
        if best_score > 0:
            return best_score
        if not has_sat and not has_act:
            return 0
        return 5.0

    # 研究生项目看 GRE
    if req.require_gre and req.min_gre is not None:
        if user.get("gre_submitted") and user.get("gre") is not None:
            surplus = user["gre"] - req.min_gre
            if surplus >= 10:
                return 15.0
            if surplus >= 5:
                return 12.0
            if surplus >= 0:
                return 9.0
            return 3.0
        return 0

    return 15.0  # 无考试要求，满分


def score_soft_background(user: dict) -> float:
    """软背景得分 (满分 15)
    - 科研: 每个 5 分，上限 2 个
    - 实习: 每个 2 分，上限 3 个
    - 论文: 每个 3 分，上限 2 篇
    - 竞赛: 校级 1 / 省级 2 / 国家级 3，上限 3 分
    """
    score = 0.0
    score += min(user.get("research_count", 0), 2) * 5.0
    score += min(user.get("internship_count", 0), 3) * 2.0
    score += min(user.get("papers_count", 0), 2) * 3.0
    comp_base = COMPETITION_SCORES.get(user.get("competition_level", "无"), 0)
    score += min(comp_base, 3.0)
    return min(score, 15.0)


def score_budget(user_budget: float or None, tuition_per_year: float or None, years: float or None) -> float:
    """预算匹配得分 (满分 10)"""
    if user_budget is None or tuition_per_year is None:
        return 10.0  # 无法判断，不扣分
    if years is None:
        years = 2.0
    # 总花费 = 学费/年 × 年数
    total = tuition_per_year * years
    if total <= user_budget:
        return 10.0
    if total <= user_budget * 1.5:
        return 5.0
    return 0.0


def score_major(user_major: str or None, program_major: str or None) -> float:
    """专业匹配得分 (满分 10)"""
    if user_major is None or program_major is None:
        return 10.0
    if user_major == program_major:
        return 10.0
    related = RELATED_MAJORS.get(user_major, [])
    if program_major in related:
        return 5.0
    return 0.0


def score_school_tier(user_tier: str, required_tier: str) -> float:
    """学校层级得分 (满分 10)"""
    if required_tier == "无限制":
        return 10.0
    user_lv = TIER_HIERARCHY.get(user_tier, 0)
    req_lv = TIER_HIERARCHY.get(required_tier, 0)
    diff = user_lv - req_lv
    if diff >= 2:
        return 10.0
    if diff >= 1:
        return 9.0
    if diff >= 0:
        return 7.0
    return 0


def classify_match(score: float) -> str:
    """根据总分判定冲刺/主申/保底"""
    if score >= 80:
        return "冲刺"
    if score >= 60:
        return "主申"
    return "保底"


def calculate_match(user: dict, program, req) -> dict:
    """对单个项目计算完整匹配得分"""
    normalized_gpa = user.get("normalized_gpa", user.get("gpa", 0))

    s_gpa = score_gpa(normalized_gpa, req.min_gpa)
    s_tier = score_school_tier(user.get("school_tier", ""), req.school_tier_requirement)
    s_lang = score_language(user.get("toefl"), user.get("ielts"), req.min_toefl, req.min_ielts)
    s_exam = score_exam(user, req)
    s_soft = score_soft_background(user)
    s_budget = score_budget(user.get("annual_budget"), program.tuition_per_year, program.duration_years)
    s_major = score_major(user.get("major_category"), program.major_category)

    total = s_gpa + s_tier + s_lang + s_exam + s_soft + s_budget + s_major
    total = round(min(total, 100.0), 1)

    breakdown = {
        "gpa": s_gpa,
        "school_tier": s_tier,
        "language": s_lang,
        "exam": s_exam,
        "soft_background": s_soft,
        "budget": s_budget,
        "major": s_major,
    }

    return {
        "match_score": total,
        "match_label": classify_match(total),
        "score_breakdown": breakdown,
        "normalized_gpa": normalized_gpa,
    }


def hard_filter(user: dict, program, req) -> bool:
    """硬性条件过滤：不达标直接排除"""
    normalized_gpa = user.get("normalized_gpa", user.get("gpa", 0))
    # GPA 硬性门槛（容忍 0.1 偏差）
    if normalized_gpa < req.min_gpa - 0.1:
        return False
    # 学校层级
    if not meets_school_tier(user.get("school_tier", ""), req.school_tier_requirement):
        return False
    # 语言：至少有一项达到最低要求
    if not meets_language(user.get("toefl"), user.get("ielts"), req.min_toefl, req.min_ielts):
        return False
    return True
