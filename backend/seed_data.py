"""种子数据 v3 — 填充所有新字段: name_en, acceptance_rate, avg_admitted_ielts, source, last_updated"""
from datetime import datetime, timezone
from database import engine, SessionLocal, Base
from models import University, Program, AdmissionRequirement

Base.metadata.create_all(bind=engine)
db = SessionLocal()

# 清理旧数据
db.query(AdmissionRequirement).delete()
db.query(Program).delete()
db.query(University).delete()

now = datetime.now(timezone.utc)

# ===== 大学 (含 name_en, name_cn, tuition_min/max, source) =====
universities = [
    # 美国 (5)
    {"id": 1, "name": "麻省理工学院 (MIT)", "name_en": "Massachusetts Institute of Technology", "name_cn": "麻省理工学院",
     "country": "美国", "ranking": 1, "qs_ranking": 1, "usnews_ranking": 2, "city": "马萨诸塞州剑桥",
     "website": "https://www.mit.edu", "tuition_min": 42.0, "tuition_max": 45.0, "source": "manual"},
    {"id": 2, "name": "斯坦福大学 (Stanford)", "name_en": "Stanford University", "name_cn": "斯坦福大学",
     "country": "美国", "ranking": 3, "qs_ranking": 6, "usnews_ranking": 3, "city": "加利福尼亚州斯坦福",
     "website": "https://www.stanford.edu", "tuition_min": 40.0, "tuition_max": 44.0, "source": "manual"},
    {"id": 3, "name": "加州大学伯克利分校 (UC Berkeley)", "name_en": "University of California, Berkeley", "name_cn": "加州大学伯克利分校",
     "country": "美国", "ranking": 10, "qs_ranking": 12, "usnews_ranking": 4, "city": "加利福尼亚州伯克利",
     "website": "https://www.berkeley.edu", "tuition_min": 25.0, "tuition_max": 32.0, "source": "manual"},
    {"id": 4, "name": "卡内基梅隆大学 (CMU)", "name_en": "Carnegie Mellon University", "name_cn": "卡内基梅隆大学",
     "country": "美国", "ranking": 28, "qs_ranking": 28, "usnews_ranking": 28, "city": "宾夕法尼亚州匹兹堡",
     "website": "https://www.cmu.edu", "tuition_min": 35.0, "tuition_max": 40.0, "source": "manual"},
    {"id": 5, "name": "哥伦比亚大学 (Columbia)", "name_en": "Columbia University", "name_cn": "哥伦比亚大学",
     "country": "美国", "ranking": 23, "qs_ranking": 22, "usnews_ranking": 8, "city": "纽约州纽约",
     "website": "https://www.columbia.edu", "tuition_min": 38.0, "tuition_max": 48.0, "source": "manual"},
    # 英国 (4)
    {"id": 6, "name": "牛津大学 (Oxford)", "name_en": "University of Oxford", "name_cn": "牛津大学",
     "country": "英国", "ranking": 5, "qs_ranking": 3, "usnews_ranking": 5, "city": "牛津",
     "website": "https://www.ox.ac.uk", "tuition_min": 28.0, "tuition_max": 38.0, "source": "manual"},
    {"id": 7, "name": "剑桥大学 (Cambridge)", "name_en": "University of Cambridge", "name_cn": "剑桥大学",
     "country": "英国", "ranking": 6, "qs_ranking": 5, "usnews_ranking": 6, "city": "剑桥",
     "website": "https://www.cam.ac.uk", "tuition_min": 27.0, "tuition_max": 37.0, "source": "manual"},
    {"id": 8, "name": "帝国理工学院 (Imperial)", "name_en": "Imperial College London", "name_cn": "帝国理工学院",
     "country": "英国", "ranking": 8, "qs_ranking": 2, "usnews_ranking": 13, "city": "伦敦",
     "website": "https://www.imperial.ac.uk", "tuition_min": 30.0, "tuition_max": 36.0, "source": "manual"},
    {"id": 9, "name": "伦敦大学学院 (UCL)", "name_en": "UCL", "name_cn": "伦敦大学学院",
     "country": "英国", "ranking": 15, "qs_ranking": 9, "usnews_ranking": 10, "city": "伦敦",
     "website": "https://www.ucl.ac.uk", "tuition_min": 24.0, "tuition_max": 33.0, "source": "manual"},
    # 加拿大 (3)
    {"id": 10, "name": "多伦多大学 (U of Toronto)", "name_en": "University of Toronto", "name_cn": "多伦多大学",
     "country": "加拿大", "ranking": 25, "qs_ranking": 25, "usnews_ranking": 18, "city": "安大略省多伦多",
     "website": "https://www.utoronto.ca", "tuition_min": 12.0, "tuition_max": 18.0, "source": "manual"},
    {"id": 11, "name": "不列颠哥伦比亚大学 (UBC)", "name_en": "University of British Columbia", "name_cn": "不列颠哥伦比亚大学",
     "country": "加拿大", "ranking": 34, "qs_ranking": 34, "usnews_ranking": 32, "city": "不列颠哥伦比亚省温哥华",
     "website": "https://www.ubc.ca", "tuition_min": 10.0, "tuition_max": 16.0, "source": "manual"},
    {"id": 12, "name": "麦吉尔大学 (McGill)", "name_en": "McGill University", "name_cn": "麦吉尔大学",
     "country": "加拿大", "ranking": 31, "qs_ranking": 29, "usnews_ranking": 36, "city": "魁北克省蒙特利尔",
     "website": "https://www.mcgill.ca", "tuition_min": 10.0, "tuition_max": 14.0, "source": "manual"},
    # 澳大利亚 (3)
    {"id": 13, "name": "墨尔本大学 (Melbourne)", "name_en": "University of Melbourne", "name_cn": "墨尔本大学",
     "country": "澳大利亚", "ranking": 33, "qs_ranking": 13, "usnews_ranking": 26, "city": "维多利亚州墨尔本",
     "website": "https://www.unimelb.edu.au", "tuition_min": 15.0, "tuition_max": 22.0, "source": "manual"},
    {"id": 14, "name": "澳大利亚国立大学 (ANU)", "name_en": "Australian National University", "name_cn": "澳大利亚国立大学",
     "country": "澳大利亚", "ranking": 49, "qs_ranking": 30, "usnews_ranking": 50, "city": "堪培拉",
     "website": "https://www.anu.edu.au", "tuition_min": 14.0, "tuition_max": 20.0, "source": "manual"},
    {"id": 15, "name": "悉尼大学 (Sydney)", "name_en": "University of Sydney", "name_cn": "悉尼大学",
     "country": "澳大利亚", "ranking": 41, "qs_ranking": 18, "usnews_ranking": 27, "city": "新南威尔士州悉尼",
     "website": "https://www.sydney.edu.au", "tuition_min": 15.0, "tuition_max": 21.0, "source": "manual"},
]

for u in universities:
    db.add(University(**u, last_updated=now))
db.flush()

# ===== 项目 (含 source) =====
programs = [
    # pid, uid, name, degree, major_cat, tuition/yr, scholarship, deadline, duration, season
    (1, 1, "计算机科学硕士 (MSCS)", "硕士", "CS", 42.0,
     "MIT 提供有限的院长奖学金，通常覆盖 50% 学费。",
     "2025-12-15", 2.0, "Fall"),
    (2, 2, "电子工程硕士 (MSEE)", "硕士", "EE", 40.0,
     "斯坦福工程学院提供基于成绩的奖学金，最高可达全额学费。",
     "2025-12-01", 2.0, "Fall"),
    (3, 3, "数据科学硕士 (MDS)", "硕士", "Data Science", 28.0,
     "伯克利 MIDS 项目提供有限的按需奖学金。",
     "2026-01-06", 1.5, "Fall"),
    (4, 4, "软件工程硕士 (MSE)", "硕士", "CS", 38.0,
     "CMU 工程学院提供院长奖学金和研究助理职位。",
     "2025-12-15", 2.0, "Fall"),
    (5, 5, "金融工程硕士 (MFE)", "硕士", "Business", 45.0,
     "哥伦比亚大学提供优秀奖学金（基于成绩），覆盖学费的 25%-50%。",
     "2026-01-05", 1.5, "Fall"),
    (6, 6, "计算机科学硕士 (MSc CS)", "硕士", "CS", 32.0,
     "牛津大学克拉伦登奖学金面向所有研究生，覆盖全额学费并提供生活津贴。",
     "2025-12-01", 1.0, "Fall"),
    (7, 7, "机器学习硕士 (MSc ML)", "硕士", "CS", 35.0,
     "剑桥信托基金向国际学生提供奖学金，覆盖学费的 25%-100%。",
     "2025-12-03", 1.0, "Fall"),
    (8, 8, "人工智能硕士 (MSc AI)", "硕士", "CS", 33.0,
     "帝国理工学院校长奖学金价值 10,000 英镑。",
     "2026-01-15", 1.0, "Fall"),
    (9, 9, "数据科学硕士 (MSc DS)", "硕士", "Data Science", 30.0,
     "UCL 全球硕士奖学金向国际学生提供 15,000 英镑资助。",
     "2026-03-31", 1.0, "Fall"),
    (10, 10, "计算机科学硕士 (MSc CS)", "硕士", "CS", 15.0,
     "多伦多大学提供研究生资助包，包括助教职位和学费减免。",
     "2025-12-01", 2.0, "Fall"),
    (11, 11, "数据科学硕士 (MDS)", "硕士", "Data Science", 13.0,
     "UBC 提供国际学费奖学金和研究生助教职位。",
     "2026-01-15", 1.5, "Fall"),
    (12, 12, "电子工程硕士 (MEng EE)", "硕士", "EE", 12.0,
     "麦吉尔大学工程学院提供基于成绩的入学奖学金。",
     "2025-12-15", 2.0, "Fall"),
    (13, 13, "计算机科学硕士 (MSc CS)", "硕士", "CS", 18.0,
     "墨尔本研究奖学金向高质量研究型申请人提供学费减免和生活津贴。",
     "2025-10-31", 2.0, "Fall"),
    (14, 14, "信息技术硕士 (MIT)", "硕士", "CS", 16.0,
     "ANU 校长国际奖学金覆盖学费的 25%-50%。",
     "2025-11-30", 2.0, "Fall"),
    (15, 15, "数据科学硕士 (MDS)", "硕士", "Data Science", 17.0,
     "悉尼大学国际学生奖学金覆盖学费的 20%-40%。",
     "2025-11-15", 1.5, "Fall"),
]

for pid, uid, name, degree, major_cat, tuition, scholarship, deadline, duration, season in programs:
    db.add(Program(
        id=pid, university_id=uid, name=name, degree_level=degree,
        major_category=major_cat, tuition_per_year=tuition,
        scholarship_info=scholarship, application_deadline=deadline,
        duration_years=duration, season=season,
        source="manual", last_updated=now,
    ))
db.flush()

# ===== 录取要求 (含 acceptance_rate, avg_admitted_ielts, source) =====
requirements = [
    # pid, gpa, toefl, ielts, gre_req, min_gre, tier,  acceptance_rate,
    # avg_gpa, avg_toefl, avg_ielts, avg_gre, notes
    (1, 3.8, 105, 7.5, True, 325, "985", 0.04,
     3.85, 108, 7.8, 328,
     "MIT CS 是全球最顶尖的项目。强烈偏好有研究经验的申请人。"),
    (2, 3.7, 104, 7.5, True, 325, "985", 0.04,
     3.80, 106, 7.7, 327,
     "斯坦福 EE 硕士录取竞争极其激烈，研究经历是重要加分项。"),
    (3, 3.6, 100, 7.0, True, 320, "985", 0.15,
     3.75, 103, 7.5, 323,
     "伯克利 MIDS 项目注重跨学科背景，偏好有编程和统计经验的申请人。"),
    (4, 3.5, 100, 7.0, True, 320, "211", 0.17,
     3.60, 102, 7.3, 322,
     "CMU 软件工程项目以实践为导向，注重项目经验和团队协作能力。"),
    (5, 3.6, 102, 7.0, True, 322, "985", 0.04,
     3.72, 105, 7.5, 325,
     "哥伦比亚 MFE 偏好有量化背景的申请人，GMAT≥700 或 GRE≥322 均可。"),
    (6, 3.7, 105, 7.5, False, None, "985", 0.17,
     3.78, 108, 7.8, None,
     "牛津 CS 硕士是一年制密集项目，面试表现对录取至关重要。"),
    (7, 3.8, 108, 7.5, False, None, "985", 0.21,
     3.88, 110, 7.9, None,
     "剑桥 ML 硕士竞争激烈，偏好有数学或物理背景的强量化申请人。"),
    (8, 3.5, 100, 7.0, False, None, "211", 0.14,
     3.62, 102, 7.3, None,
     "帝国理工 AI 硕士在英国排名前列，注重编程能力和项目经历。"),
    (9, 3.4, 98, 7.0, False, None, "211", 0.12,
     3.55, 100, 7.2, None,
     "UCL 数据科学硕士欢迎来自不同背景的申请人，但要求具备基本的编程和统计能力。"),
    (10, 3.5, 100, 7.0, True, 318, "211", 0.43,
     3.60, 102, 7.3, 320,
     "多伦多大学 CS 硕士提供研究型和授课型两种路径，研究型有更高资助机会。"),
    (11, 3.4, 98, 6.5, False, None, "211", 0.52,
     3.52, 100, 7.0, None,
     "UBC 数据科学硕士为期 10 个月，侧重行业应用，含 Capstone 项目。"),
    (12, 3.3, 95, 7.0, True, 315, "211", 0.46,
     3.45, 98, 7.2, 318,
     "麦吉尔大学 ECE 项目提供论文型和非论文型两个方向。"),
    (13, 3.2, 90, 6.5, False, None, "无限制", 0.40,
     3.38, 93, 7.0, None,
     "墨尔本大学 CS 硕士适合转专业申请人，提供基础课程衔接。"),
    (14, 3.0, 80, 6.5, False, None, "无限制", 0.35,
     3.20, 85, 6.8, None,
     "ANU 信息技术硕士 GPA 门槛较低，注重个人陈述和推荐信。"),
    (15, 3.2, 88, 6.5, False, None, "无限制", 0.30,
     3.35, 90, 6.8, None,
     "悉尼大学数据科学硕士适合有一定数学基础的毕业生。"),
]

for (pid, gpa, toefl, ielts, gre_req, min_gre, tier, acpt_rate,
     avg_gpa, avg_toefl, avg_ielts, avg_gre, notes) in requirements:
    db.add(AdmissionRequirement(
        program_id=pid,
        min_gpa=gpa, min_toefl=toefl, min_ielts=ielts,
        require_gre=gre_req, min_gre=min_gre,
        school_tier_requirement=tier,
        acceptance_rate=acpt_rate,
        avg_admitted_gpa=avg_gpa if avg_gpa else None,
        avg_admitted_toefl=avg_toefl if avg_toefl else None,
        avg_admitted_ielts=avg_ielts if avg_ielts else None,
        avg_admitted_gre=avg_gre if avg_gre else None,
        notes=notes,
        source="manual", last_updated=now,
    ))

db.commit()
db.close()

print("Seed data v3: 15 universities + 15 programs + 15 requirements (all new fields filled).")
print("Fields: name_en, name_cn, tuition_min/max, acceptance_rate, avg_admitted_ielts, source, last_updated.")
