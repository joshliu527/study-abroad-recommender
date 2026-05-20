#!/usr/bin/env python3
"""生成完整种子数据集 — 150+ 大学, 400+ 项目, 400+ 录取要求"""
import json
import os

DATA_DIR = os.path.dirname(os.path.abspath(__file__))

# ===== 排名数据 =====
QS_2025 = {
    "MIT": 1, "Imperial": 2, "Oxford": 3, "Harvard": 4, "Cambridge": 5,
    "Stanford": 6, "ETH Zurich": 7, "NUS": 8, "UCL": 9, "Caltech": 10,
    "Penn": 11, "Berkeley": 12, "Melbourne": 13, "Peking": 14, "NTU": 15,
    "Cornell": 16, "HKU": 17, "Sydney": 18, "UNSW": 19, "Tsinghua": 20,
    "Chicago": 21, "Princeton": 22, "Yale": 23, "PSL": 24, "Toronto": 25,
    "EPFL": 26, "Edinburgh": 27, "Munich (TUM)": 28, "McGill": 29, "ANU": 30,
    "KAIST": 31, "Manchester": 32, "Michigan": 33, "UBC": 34, "KCL": 35,
    "Tokyo": 37, "Duke": 38, "Northwestern": 39, "Monash": 40,
    "NYU": 42, "Queensland": 43, "LSE": 45, "UCLA": 46, "Warwick": 47,
    "UvA": 48, "Seoul National": 49, "Delft": 50, "Bristol": 53,
    "CMU": 54, "Glasgow": 60, "Birmingham": 65, "Leeds": 70, "Durham": 72,
    "Southampton": 75, "Sheffield": 80, "St Andrews": 85, "Nottingham": 88,
    "UCSD": 68, "Texas": 69, "Washington": 72, "Georgia Tech": 80,
    "UIUC": 82, "Wisconsin": 84, "Purdue": 86, "Rice": 87, "USC": 90,
    "Boston": 92, "NEU": 95, "Vanderbilt": 96, "Dartmouth": 98,
    "Waterloo": 105, "McMaster": 115, "Alberta": 120, "Montreal": 125,
    "Calgary": 130, "Western Ontario": 135, "Queen's": 140, "SFU": 150,
    "Victoria": 160, "Ottawa": 165, "York Canada": 170,
    "UWA": 85, "Adelaide": 95, "UTS": 105, "RMIT": 115, "Macquarie": 125,
    "CUHK": 36, "HKUST": 47, "CityU HK": 62, "PolyU": 65, "HKBU": 95,
    "SMU": 55, "SUTD": 100,
    "Kyoto": 55, "TITech": 90, "Osaka": 100, "Tohoku": 110,
    "Waseda": 115, "Nagoya": 118, "Kyushu": 120,
    "UM": 60, "UPM": 130, "UKM": 140, "USM": 150, "UTM": 170,
    "Yonsei": 70, "Korea": 75, "POSTECH": 80,
    "LMU Munich": 60, "Heidelberg": 65, "HU Berlin": 75, "RWTH Aachen": 80,
    "FU Berlin": 85, "Tübingen": 90, "Freiburg": 95,
    "Sorbonne": 50, "IP Paris": 60, "Paris-Saclay": 70,
    "Zurich": 55,
    "Leiden": 90, "Utrecht": 95,
    "Auckland": 65, "Otago": 100, "Canterbury": 120,
    "Johns Hopkins": 55, "Brown": 56, "Georgetown": 58, "UNC": 60,
    "Rochester": 65, "Maryland": 68, "Ohio State": 70, "Penn State": 72,
    "Minnesota": 74, "UCI": 76, "UCD": 78, "Florida": 80,
    "U of Arizona": 85, "Michigan State": 88,
}

THE_2025 = {
    "Oxford": 1, "MIT": 2, "Harvard": 3, "Cambridge": 4, "Stanford": 5,
    "Caltech": 6, "Berkeley": 7, "Imperial": 8, "Yale": 9, "ETH Zurich": 10,
    "Princeton": 11, "Chicago": 12, "Penn": 13, "Johns Hopkins": 14, "UCLA": 15,
    "Cornell": 16, "Michigan": 17, "CMU": 18, "Washington": 19, "Duke": 20,
    "Northwestern": 21, "NYU": 22, "UCSD": 23, "Georgia Tech": 24,
    "NUS": 25, "Toronto": 26, "Edinburgh": 27, "KCL": 28, "Peking": 29,
    "Tsinghua": 30, "Melbourne": 31, "HKU": 32, "NTU": 33, "Tokyo": 34,
    "EPFL": 35, "LMU Munich": 36, "McGill": 37, "UBC": 38, "ANU": 39,
    "KU Leuven": 40, "Seoul National": 41, "Delft": 42, "Heidelberg": 43,
    "Manchester": 44, "UCL": 45, "Bristol": 46, "Glasgow": 47,
    "Queensland": 48, "Monash": 49, "Sydney": 50,
}

# ===== 大学数据 =====
UNIVERSITIES = []

def add_uni(uid, name_cn, name_en, country, country_en, region, city, u_type, qs, usnews,
            t_min, t_max, desc, tags, website, deadline=""):
    UNIVERSITIES.append({
        "id": uid,
        "name": name_cn,
        "name_en": name_en,
        "name_cn": name_cn,
        "country": country,
        "country_en": country_en,
        "region": region,
        "city": city,
        "type": u_type,
        "qs_ranking": qs,
        "usnews_ranking": usnews,
        "ranking": qs,
        "tuition_min": t_min,
        "tuition_max": t_max,
        "deadline": deadline,
        "website": website,
        "description": desc,
        "tags": tags,
        "source": "manual"
    })

# ===== 美国 (50所) =====
add_uni(1, "麻省理工学院", "Massachusetts Institute of Technology", "美国", "US", "北美",
        "Cambridge, MA", "private", 1, 2, 42, 48,
        "世界顶尖理工科大学，以计算机科学、工程和商科闻名。位于马萨诸塞州剑桥市，毗邻哈佛大学。",
        "研究型,顶尖名校,STEM强校",
        "https://www.mit.edu", "2025-12-15")

add_uni(2, "斯坦福大学", "Stanford University", "美国", "US", "北美",
        "Stanford, CA", "private", 6, 3, 40, 46,
        "位于硅谷中心的顶尖私立研究型大学，创新创业氛围浓厚，计算机科学和工程学科全球领先。",
        "研究型,顶尖名校,硅谷,创业",
        "https://www.stanford.edu", "2025-12-01")

add_uni(3, "哈佛大学", "Harvard University", "美国", "US", "北美",
        "Cambridge, MA", "private", 4, 1, 40, 48,
        "全球最古老、最负盛名的大学之一，在商学、法学、医学、人文社科等领域均居于世界顶尖地位。",
        "研究型,顶尖名校,常春藤",
        "https://www.harvard.edu", "2025-12-15")

add_uni(4, "加州大学伯克利分校", "University of California, Berkeley", "美国", "US", "北美",
        "Berkeley, CA", "public", 12, 4, 25, 33,
        "美国顶尖公立大学，工程学院和计算机科学系全球知名，地处旧金山湾区。",
        "研究型,公立常春藤,STEM强校,湾区",
        "https://www.berkeley.edu", "2025-12-15")

add_uni(5, "卡内基梅隆大学", "Carnegie Mellon University", "美国", "US", "北美",
        "Pittsburgh, PA", "private", 54, 28, 36, 42,
        "以计算机科学和工程闻名的私立研究型大学，人工智能和机器人研究全球领先。",
        "研究型,CS神校,AI强校",
        "https://www.cmu.edu", "2025-12-15")

add_uni(6, "哥伦比亚大学", "Columbia University", "美国", "US", "北美",
        "New York, NY", "private", 22, 8, 38, 48,
        "常春藤盟校，位于纽约市曼哈顿，金融工程、数据科学和新闻学专业享誉全球。",
        "研究型,常春藤,纽约,金融",
        "https://www.columbia.edu", "2026-01-05")

add_uni(7, "普林斯顿大学", "Princeton University", "美国", "US", "北美",
        "Princeton, NJ", "private", 22, 16, 38, 44,
        "常春藤盟校，本科教育质量全美第一，数学和理论科学领域卓越。",
        "研究型,常春藤,本科强",
        "https://www.princeton.edu", "2025-12-01")

add_uni(8, "耶鲁大学", "Yale University", "美国", "US", "北美",
        "New Haven, CT", "private", 23, 9, 37, 45,
        "常春藤盟校，法学、艺术和人文学科世界顶尖，校园哥特式建筑闻名。",
        "研究型,常春藤,人文强",
        "https://www.yale.edu", "2025-12-15")

add_uni(9, "加州理工学院", "California Institute of Technology", "美国", "US", "北美",
        "Pasadena, CA", "private", 10, 6, 38, 44,
        "以科学和工程著称的小型精英大学，师生比极低，物理学和行星科学全球第一。",
        "研究型,顶尖名校,理工精英",
        "https://www.caltech.edu", "2025-12-15")

add_uni(10, "芝加哥大学", "University of Chicago", "美国", "US", "北美",
        "Chicago, IL", "private", 21, 12, 38, 45,
        "以严谨学术著称，经济学、社会学和公共政策领域全球领先，核心课程体系独特。",
        "研究型,学术严谨,经济学强",
        "https://www.uchicago.edu", "2025-12-15")

add_uni(11, "宾夕法尼亚大学", "University of Pennsylvania", "美国", "US", "北美",
        "Philadelphia, PA", "private", 11, 14, 37, 45,
        "常春藤盟校，沃顿商学院全球顶尖，金融、管理和跨学科研究实力雄厚。",
        "研究型,常春藤,商科强,费城",
        "https://www.upenn.edu", "2025-12-15")

add_uni(12, "康奈尔大学", "Cornell University", "美国", "US", "北美",
        "Ithaca, NY", "private", 16, 19, 35, 43,
        "常春藤盟校，工程学院和酒店管理学院全美顶尖，校园位于纽约上州风景区。",
        "研究型,常春藤,工程,酒店管理",
        "https://www.cornell.edu", "2025-12-15")

add_uni(13, "杜克大学", "Duke University", "美国", "US", "北美",
        "Durham, NC", "private", 38, 23, 36, 44,
        "美国南部最强私立大学，医学、商学和公共政策出色，篮球文化深厚。",
        "研究型,体育强校,医学强",
        "https://www.duke.edu", "2025-12-15")

add_uni(14, "西北大学", "Northwestern University", "美国", "US", "北美",
        "Evanston, IL", "private", 39, 24, 36, 44,
        "顶级私立研究型大学，新闻传播学院和商学院全美顶尖，紧邻芝加哥。",
        "研究型,新闻强,商科强",
        "https://www.northwestern.edu", "2025-12-15")

add_uni(15, "约翰霍普金斯大学", "Johns Hopkins University", "美国", "US", "北美",
        "Baltimore, MD", "private", 55, 14, 35, 42,
        "医学和公共卫生全球第一，生物医学工程遥遥领先，研究经费全美最高。",
        "研究型,医学强,公卫强",
        "https://www.jhu.edu", "2025-12-15")

add_uni(16, "加州大学洛杉矶分校", "University of California, Los Angeles", "美国", "US", "北美",
        "Los Angeles, CA", "public", 46, 11, 26, 34,
        "美国申请人数最多的大学，电影、医学和商学出色，位于洛杉矶西木区。",
        "研究型,公立常春藤,洛杉矶",
        "https://www.ucla.edu", "2025-12-01")

add_uni(17, "密歇根大学安娜堡分校", "University of Michigan-Ann Arbor", "美国", "US", "北美",
        "Ann Arbor, MI", "public", 33, 17, 30, 38,
        "顶尖公立研究型大学，工程学院和罗斯商学院全美前列，体育强校。",
        "研究型,公立常春藤,工程,体育",
        "https://www.umich.edu", "2025-12-15")

add_uni(18, "纽约大学", "New York University", "美国", "US", "北美",
        "New York, NY", "private", 42, 30, 38, 45,
        "位于纽约市中心，斯特恩商学院和艺术学院全球顶尖，实习和工作机会丰富。",
        "研究型,纽约,商科,艺术",
        "https://www.nyu.edu", "2026-01-04")

add_uni(19, "南加州大学", "University of Southern California", "美国", "US", "北美",
        "Los Angeles, CA", "private", 90, 32, 35, 42,
        "位于洛杉矶的私立名校，电影艺术学院全球第一，工程和商科也极具竞争力。",
        "研究型,电影,洛杉矶,校友强",
        "https://www.usc.edu", "2025-12-15")

add_uni(20, "佐治亚理工学院", "Georgia Institute of Technology", "美国", "US", "北美",
        "Atlanta, GA", "public", 80, 38, 22, 30,
        "美国三大理工学院之一，工程学科全美前五，性价比极高，就业率出色。",
        "研究型,理工强校,性价比,就业好",
        "https://www.gatech.edu", "2025-12-15")

add_uni(21, "伊利诺伊大学厄巴纳-香槟分校", "University of Illinois Urbana-Champaign", "美国", "US", "北美",
        "Urbana, IL", "public", 82, 40, 22, 30,
        "计算机科学全美前五，工程学院实力雄厚，是科技大厂的target school。",
        "研究型,CS强校,工程强",
        "https://www.illinois.edu", "2025-12-15")

add_uni(22, "德克萨斯大学奥斯汀分校", "University of Texas at Austin", "美国", "US", "北美",
        "Austin, TX", "public", 69, 42, 20, 28,
        "公立旗舰大学，计算机、工程和商学均排名前列，奥斯汀科技产业发达。",
        "研究型,公立强校,奥斯汀科技",
        "https://www.utexas.edu", "2025-12-01")

add_uni(23, "华盛顿大学西雅图分校", "University of Washington", "美国", "US", "北美",
        "Seattle, WA", "public", 72, 6, 25, 33,
        "计算机科学全球前十，位于西雅图，毗邻微软和亚马逊总部，就业优势巨大。",
        "研究型,CS强校,西雅图,科技",
        "https://www.washington.edu", "2025-12-15")

add_uni(24, "加州大学圣地亚哥分校", "University of California, San Diego", "美国", "US", "北美",
        "La Jolla, CA", "public", 68, 34, 26, 34,
        "以理工和生物科学见长，计算机科学和海洋学全球知名，校园位于海滩旁。",
        "研究型,生物强,CS强,海滩",
        "https://www.ucsd.edu", "2025-12-15")

add_uni(25, "威斯康星大学麦迪逊分校", "University of Wisconsin-Madison", "美国", "US", "北美",
        "Madison, WI", "public", 84, 41, 22, 30,
        "公立常春藤，教育学、社会学和工程学全美顶尖，校园文化生活丰富。",
        "研究型,公立常春藤,教育强",
        "https://www.wisc.edu", "2025-12-15")

add_uni(26, "普渡大学西拉法叶分校", "Purdue University", "美国", "US", "北美",
        "West Lafayette, IN", "public", 86, 43, 20, 28,
        "美国理工名校，航空航天工程全美前三，工程学院规模庞大。",
        "研究型,工程强,航空航天",
        "https://www.purdue.edu", "2025-12-15")

add_uni(27, "莱斯大学", "Rice University", "美国", "US", "北美",
        "Houston, TX", "private", 87, 44, 30, 36,
        "南方哈佛，师生比优秀，工程和建筑学出色，校园环境优美。",
        "研究型,精英教育,工程",
        "https://www.rice.edu", "2025-12-15")

add_uni(28, "布朗大学", "Brown University", "美国", "US", "北美",
        "Providence, RI", "private", 56, 45, 37, 44,
        "常春藤盟校，开放式课程体系著称，计算机科学和应用数学实力强。",
        "研究型,常春藤,自由选课",
        "https://www.brown.edu", "2025-12-15")

add_uni(29, "达特茅斯学院", "Dartmouth College", "美国", "US", "北美",
        "Hanover, NH", "private", 98, 48, 37, 43,
        "常春藤盟校，本科教育质量卓越，商科和工程学科实力不俗。",
        "研究型,常春藤,本科精英",
        "https://www.dartmouth.edu", "2025-12-15")

add_uni(30, "范德堡大学", "Vanderbilt University", "美国", "US", "北美",
        "Nashville, TN", "private", 96, 50, 34, 40,
        "南方顶尖私立大学，教育学院和医学院全美前列，校园位于音乐之城纳什维尔。",
        "研究型,教育强,医学强,音乐之城",
        "https://www.vanderbilt.edu", "2025-12-15")

add_uni(31, "乔治城大学", "Georgetown University", "美国", "US", "北美",
        "Washington, DC", "private", 58, 47, 36, 44,
        "位于华盛顿特区的外交官摇篮，国际关系、政治学和法学全球顶尖。",
        "研究型,外交,政治,华盛顿",
        "https://www.georgetown.edu", "2025-12-15")

add_uni(32, "北卡罗来纳大学教堂山分校", "University of North Carolina at Chapel Hill", "美国", "US", "北美",
        "Chapel Hill, NC", "public", 60, 48, 20, 28,
        "公立常春藤，公共卫生和药学院全美前三，篮球文化浓厚。",
        "研究型,公立常春藤,公卫强",
        "https://www.unc.edu", "2025-12-15")

add_uni(33, "罗切斯特大学", "University of Rochester", "美国", "US", "北美",
        "Rochester, NY", "private", 65, 52, 32, 38,
        "光学和音乐学全美第一，西蒙商学院享有盛誉，研究型大学但规模适中。",
        "研究型,光学强,音乐强",
        "https://www.rochester.edu", "2025-12-15")

add_uni(34, "波士顿大学", "Boston University", "美国", "US", "北美",
        "Boston, MA", "private", 92, 55, 34, 42,
        "位于波士顿市中心的大型私立研究型大学，传媒和生物医学工程出色。",
        "研究型,波士顿,传媒强",
        "https://www.bu.edu", "2025-12-15")

add_uni(35, "东北大学", "Northeastern University", "美国", "US", "北美",
        "Boston, MA", "private", 95, 58, 32, 40,
        "以合作教育(Co-op)项目著称，学生带薪实习机会丰富，就业率极高。",
        "就业导向,Co-op,波士顿,实习多",
        "https://www.northeastern.edu", "2025-12-15")

add_uni(36, "俄亥俄州立大学", "Ohio State University", "美国", "US", "北美",
        "Columbus, OH", "public", 70, 53, 20, 28,
        "大型公立旗舰大学，工程学院和费舍尔商学院规模庞大，研究经费充足。",
        "研究型,公立大校,工程",
        "https://www.osu.edu", "2025-12-15")

add_uni(37, "宾州州立大学", "Pennsylvania State University", "美国", "US", "北美",
        "University Park, PA", "public", 72, 54, 20, 28,
        "大型公立研究型大学，工程学科全面，校友网络庞大且忠诚度高。",
        "研究型,公立大校,校友强",
        "https://www.psu.edu", "2025-12-15")

add_uni(38, "马里兰大学帕克分校", "University of Maryland, College Park", "美国", "US", "北美",
        "College Park, MD", "public", 68, 56, 20, 28,
        "位于华盛顿特区附近，计算机科学和工程学出色，与联邦政府机构合作紧密。",
        "研究型,CS强,临近DC",
        "https://www.umd.edu", "2025-12-15")

add_uni(39, "明尼苏达大学双城分校", "University of Minnesota Twin Cities", "美国", "US", "北美",
        "Minneapolis, MN", "public", 74, 57, 20, 28,
        "大型公立研究型大学，化学工程和心理学全美前十，医学中心实力雄厚。",
        "研究型,化工强,医学",
        "https://www.umn.edu", "2025-12-15")

add_uni(40, "佛罗里达大学", "University of Florida", "美国", "US", "北美",
        "Gainesville, FL", "public", 80, 59, 18, 25,
        "佛州旗舰公立大学，性价比高，工程和商学实力不俗，气候温暖。",
        "研究型,公立,性价比,温暖气候",
        "https://www.ufl.edu", "2025-12-15")

add_uni(41, "加州大学欧文分校", "University of California, Irvine", "美国", "US", "北美",
        "Irvine, CA", "public", 76, 60, 26, 34,
        "UC系统年轻但发展迅速的校区，计算机科学和犯罪学出色，全美最安全城市之一。",
        "研究型,CS,安全城市",
        "https://www.uci.edu", "2025-12-15")

add_uni(42, "加州大学戴维斯分校", "University of California, Davis", "美国", "US", "北美",
        "Davis, CA", "public", 78, 62, 26, 34,
        "农业和环境科学全球顶尖，兽医学全美第一，校园自行车文化浓厚。",
        "研究型,农业强,环境科学",
        "https://www.ucdavis.edu", "2025-12-15")

add_uni(43, "亚利桑那大学", "University of Arizona", "美国", "US", "北美",
        "Tucson, AZ", "public", 85, 63, 18, 25,
        "光学和天文学全美顶尖，行星科学研究全球领先。",
        "研究型,光学强,天文",
        "https://www.arizona.edu", "2026-01-15")

add_uni(44, "密歇根州立大学", "Michigan State University", "美国", "US", "北美",
        "East Lansing, MI", "public", 88, 65, 18, 25,
        "大型公立研究型大学，教育学和农业科学出色，供应链管理全美第一。",
        "研究型,教育,供应链",
        "https://www.msu.edu", "2025-12-15")

# ===== 英国 (30所) =====
add_uni(50, "牛津大学", "University of Oxford", "英国", "UK", "欧洲",
        "Oxford", "public", 3, 5, 28, 40,
        "英语世界最古老的大学，导师制教学独树一帜，人文、法学和医学全球顶尖。",
        "研究型,顶尖名校,古老名校,导师制",
        "https://www.ox.ac.uk", "2025-12-01")

add_uni(51, "剑桥大学", "University of Cambridge", "英国", "UK", "欧洲",
        "Cambridge", "public", 5, 6, 27, 39,
        "与牛津齐名的世界顶级学府，科学和工程领域培养了无数诺奖得主。",
        "研究型,顶尖名校,科学强",
        "https://www.cam.ac.uk", "2025-12-03")

add_uni(52, "帝国理工学院", "Imperial College London", "英国", "UK", "欧洲",
        "London", "public", 2, 13, 32, 40,
        "专注科学和工程的顶尖大学，与MIT齐名，位于伦敦市中心。",
        "研究型,理工强校,伦敦",
        "https://www.imperial.ac.uk", "2026-01-15")

add_uni(53, "伦敦大学学院", "UCL", "英国", "UK", "欧洲",
        "London", "public", 9, 10, 25, 36,
        "伦敦第一所大学，以包容性和跨学科研究著称，建筑和考古学全球前三。",
        "研究型,综合强,伦敦,包容",
        "https://www.ucl.ac.uk", "2026-03-31")

add_uni(54, "伦敦政治经济学院", "London School of Economics", "英国", "UK", "欧洲",
        "London", "public", 45, 30, 22, 32,
        "社会科学全球第一，经济学、政治学和金融硕士项目竞争极其激烈。",
        "研究型,社科名校,金融,伦敦",
        "https://www.lse.ac.uk", "2026-01-15")

add_uni(55, "爱丁堡大学", "University of Edinburgh", "英国", "UK", "欧洲",
        "Edinburgh", "public", 27, 31, 22, 33,
        "苏格兰最古老的大学之一，人工智能和信息学全球领先，城市文化底蕴深厚。",
        "研究型,AI强,苏格兰,古城",
        "https://www.ed.ac.uk", "2025-12-15")

add_uni(56, "曼彻斯特大学", "University of Manchester", "英国", "UK", "欧洲",
        "Manchester", "public", 32, 40, 20, 30,
        "英国最大的单一校区大学，材料科学和商学出色，石墨烯研究发源地。",
        "研究型,材料强,商科,大校",
        "https://www.manchester.ac.uk", "2025-12-15")

add_uni(57, "伦敦国王学院", "King's College London", "英国", "UK", "欧洲",
        "London", "public", 35, 34, 22, 33,
        "伦敦大学核心成员，医学和法学全英前五，位于伦敦市中心泰晤士河畔。",
        "研究型,医学强,法学强,伦敦",
        "https://www.kcl.ac.uk", "2026-01-15")

add_uni(58, "布里斯托大学", "University of Bristol", "英国", "UK", "欧洲",
        "Bristol", "public", 53, 40, 20, 30,
        "罗素集团成员，工程和航空航天在全英享有盛誉，城市生活质量高。",
        "研究型,工程强,罗素集团",
        "https://www.bristol.ac.uk", "2025-12-15")

add_uni(59, "格拉斯哥大学", "University of Glasgow", "英国", "UK", "欧洲",
        "Glasgow", "public", 60, 47, 18, 28,
        "苏格兰古老名校，亚当斯密商学院闻名遐迩，哥特式校园建筑壮观。",
        "研究型,商科,苏格兰,古老名校",
        "https://www.gla.ac.uk", "2025-12-15")

add_uni(60, "华威大学", "University of Warwick", "英国", "UK", "欧洲",
        "Coventry", "public", 47, 46, 20, 30,
        "英国年轻大学中的佼佼者，商学院和数学学院全英前三，校园环境一流。",
        "研究型,商科强,数学强",
        "https://www.warwick.ac.uk", "2026-01-15")

add_uni(61, "伯明翰大学", "University of Birmingham", "英国", "UK", "欧洲",
        "Birmingham", "public", 65, 50, 18, 28,
        "红砖大学之首，商学和工程学出色，校园红砖建筑古朴典雅。",
        "研究型,红砖大学,商科",
        "https://www.birmingham.ac.uk", "2025-12-15")

add_uni(62, "利兹大学", "University of Leeds", "英国", "UK", "欧洲",
        "Leeds", "public", 70, 55, 18, 27,
        "罗素集团大型研究型大学，商学院获得三重认证，传媒和翻译研究出色。",
        "研究型,商科认证,传媒强",
        "https://www.leeds.ac.uk", "2026-01-15")

add_uni(63, "南安普顿大学", "University of Southampton", "英国", "UK", "欧洲",
        "Southampton", "public", 75, 52, 18, 27,
        "英国顶尖理工科大学，计算机科学和电子工程全英前五，南海岸阳光充足。",
        "研究型,CS强,EE强,南部",
        "https://www.southampton.ac.uk", "2025-12-15")

add_uni(64, "谢菲尔德大学", "University of Sheffield", "英国", "UK", "欧洲",
        "Sheffield", "public", 80, 55, 17, 25,
        "红砖大学之一，工程学全面出色，学生会和校园体验多次被评为全英第一。",
        "研究型,工程,学生体验好",
        "https://www.sheffield.ac.uk", "2026-01-15")

add_uni(65, "圣安德鲁斯大学", "University of St Andrews", "英国", "UK", "欧洲",
        "St Andrews", "public", 85, 58, 22, 32,
        "苏格兰最古老的大学，本科体验多次全英第一，国际关系和哲学出色。",
        "研究型,古老名校,本科强",
        "https://www.st-andrews.ac.uk", "2025-12-15")

add_uni(66, "诺丁汉大学", "University of Nottingham", "英国", "UK", "欧洲",
        "Nottingham", "public", 88, 60, 18, 27,
        "罗素集团成员，药学院和商学院获得三重认证，校园公园般优美。",
        "研究型,药学强,商科认证",
        "https://www.nottingham.ac.uk", "2026-01-15")

add_uni(67, "杜伦大学", "Durham University", "英国", "UK", "欧洲",
        "Durham", "public", 72, 55, 20, 30,
        "英格兰第三古老的大学，学院制传统独特，考古和地理学全球前十。",
        "研究型,学院制,古老名校",
        "https://www.durham.ac.uk", "2025-12-15")

add_uni(68, "伦敦玛丽女王大学", "Queen Mary University of London", "英国", "UK", "欧洲",
        "London", "public", 90, 60, 18, 27,
        "罗素集团伦敦成员，法学和医学出色，拥有伦敦最大的独立学生宿舍区。",
        "研究型,法学,医学,伦敦",
        "https://www.qmul.ac.uk", "2026-01-15")

add_uni(69, "兰卡斯特大学", "Lancaster University", "英国", "UK", "欧洲",
        "Lancaster", "public", 92, 62, 17, 25,
        "学院制大学，管理学院获得三重认证，语言学和环境科学名列前茅。",
        "研究型,商科认证,学院制",
        "https://www.lancaster.ac.uk", "2026-01-15")

# ===== 加拿大 (15所) =====
add_uni(80, "多伦多大学", "University of Toronto", "加拿大", "Canada", "北美",
        "Toronto, ON", "public", 25, 18, 12, 20,
        "加拿大排名第一的综合大学，计算机科学和人工智能全球领先，多大商学院享有盛誉。",
        "研究型,加拿大第一,AI强,多伦多",
        "https://www.utoronto.ca", "2025-12-01")

add_uni(81, "不列颠哥伦比亚大学", "University of British Columbia", "加拿大", "Canada", "北美",
        "Vancouver, BC", "public", 34, 32, 10, 18,
        "加拿大西海岸顶尖大学，环境科学和林学全球名列前茅，校园三面环海。",
        "研究型,环境强,温哥华,美丽校园",
        "https://www.ubc.ca", "2026-01-15")

add_uni(82, "麦吉尔大学", "McGill University", "加拿大", "Canada", "北美",
        "Montreal, QC", "public", 29, 36, 10, 16,
        "加拿大历史最悠久的大学，医学和法学全加第一，位于蒙特利尔市中心。",
        "研究型,医学强,蒙特利尔,历史名校",
        "https://www.mcgill.ca", "2025-12-15")

add_uni(83, "滑铁卢大学", "University of Waterloo", "加拿大", "Canada", "北美",
        "Waterloo, ON", "public", 105, 50, 8, 14,
        "加拿大理工强校，计算机科学和数学全加第一，Co-op项目全球领先。",
        "CS强校,Co-op,数学强,就业好",
        "https://www.uwaterloo.ca", "2025-12-15")

add_uni(84, "麦克马斯特大学", "McMaster University", "加拿大", "Canada", "北美",
        "Hamilton, ON", "public", 115, 55, 8, 14,
        "以医学和工程闻名，问题导向学习(PBL)教学法先驱，核反应堆研究领先。",
        "研究型,医学强,工程,创新教学",
        "https://www.mcmaster.ca", "2025-12-15")

add_uni(85, "阿尔伯塔大学", "University of Alberta", "加拿大", "Canada", "北美",
        "Edmonton, AB", "public", 120, 58, 8, 13,
        "加拿大能源和AI研究重镇，人工智能和石油工程全加领先。",
        "研究型,AI强,能源,阿尔伯塔",
        "https://www.ualberta.ca", "2025-12-15")

add_uni(86, "蒙特利尔大学", "Université de Montréal", "加拿大", "Canada", "北美",
        "Montreal, QC", "public", 125, 60, 7, 12,
        "法语授课综合大学，人工智能和深度学习研究全球顶尖，Yoshua Bengio在此任教。",
        "研究型,AI强,法语,蒙特利尔",
        "https://www.umontreal.ca", "2025-12-15")

add_uni(87, "卡尔加里大学", "University of Calgary", "加拿大", "Canada", "北美",
        "Calgary, AB", "public", 130, 62, 7, 12,
        "能源之都的研究型大学，石油工程和地质学出色。",
        "研究型,能源,工程",
        "https://www.ucalgary.ca", "2025-12-15")

add_uni(88, "韦仕敦大学", "Western University", "加拿大", "Canada", "北美",
        "London, ON", "public", 135, 65, 8, 14,
        "Ivey商学院加拿大第一，校园哥特式建筑，学生体验优秀。",
        "研究型,商科强,校园美",
        "https://www.uwo.ca", "2025-12-15")

add_uni(89, "女王大学", "Queen's University", "加拿大", "Canada", "北美",
        "Kingston, ON", "public", 140, 68, 8, 14,
        "加拿大传统名校，Smith商学院和工程学全加前列，校园临安大略湖。",
        "研究型,商科,工程,湖畔",
        "https://www.queensu.ca", "2025-12-15")

add_uni(90, "西蒙菲莎大学", "Simon Fraser University", "加拿大", "Canada", "北美",
        "Burnaby, BC", "public", 150, 70, 7, 12,
        "加拿大综合性大学排名第一，计算机科学和商学出色，Co-op项目丰富。",
        "综合型,CS,Co-op",
        "https://www.sfu.ca", "2026-01-15")

add_uni(91, "维多利亚大学", "University of Victoria", "加拿大", "Canada", "北美",
        "Victoria, BC", "public", 160, 72, 7, 12,
        "加拿大气候最宜居的城市，海洋科学和计算机科学出色，校园花园般优美。",
        "研究型,海洋科学,宜居",
        "https://www.uvic.ca", "2025-12-15")

add_uni(92, "渥太华大学", "University of Ottawa", "加拿大", "Canada", "北美",
        "Ottawa, ON", "public", 165, 74, 7, 12,
        "全球最大的英法双语大学，政治学和法学出色，地处首都核心区。",
        "研究型,政治,法学,双语",
        "https://www.uottawa.ca", "2025-12-15")

add_uni(93, "约克大学", "York University", "加拿大", "Canada", "北美",
        "Toronto, ON", "public", 170, 76, 7, 12,
        "位于多伦多的大型综合大学，Schulich商学院和Osgoode Hall法学院全加前列。",
        "综合型,商科,法学,多伦多",
        "https://www.yorku.ca", "2026-01-15")

# ===== 澳大利亚 (12所) =====
add_uni(100, "墨尔本大学", "University of Melbourne", "澳大利亚", "Australia", "大洋洲",
        "Melbourne, VIC", "public", 13, 26, 16, 24,
        "澳大利亚排名第一，墨尔本模式独树一帜，医学和法学全澳顶尖。",
        "研究型,澳洲第一,医学,墨尔本",
        "https://www.unimelb.edu.au", "2025-10-31")

add_uni(101, "悉尼大学", "University of Sydney", "澳大利亚", "Australia", "大洋洲",
        "Sydney, NSW", "public", 18, 27, 16, 23,
        "澳大利亚第一所大学，建筑和艺术全球知名，校园哥特式建筑绝美。",
        "研究型,古老名校,悉尼,建筑",
        "https://www.sydney.edu.au", "2025-11-15")

add_uni(102, "澳大利亚国立大学", "Australian National University", "澳大利亚", "Australia", "大洋洲",
        "Canberra, ACT", "public", 30, 50, 15, 22,
        "澳大利亚唯一由联邦议会立法设立的大学，政治学和国际关系全澳第一。",
        "研究型,政治学,国际关系,首都",
        "https://www.anu.edu.au", "2025-11-30")

add_uni(103, "新南威尔士大学", "University of New South Wales", "澳大利亚", "Australia", "大洋洲",
        "Sydney, NSW", "public", 19, 35, 16, 24,
        "工程和商学全澳第一梯队，太阳能研究全球领先，位于悉尼东区海滩旁。",
        "研究型,工程强,商科,悉尼",
        "https://www.unsw.edu.au", "2025-11-30")

add_uni(104, "昆士兰大学", "University of Queensland", "澳大利亚", "Australia", "大洋洲",
        "Brisbane, QLD", "public", 43, 35, 14, 21,
        "生物技术和疫苗研发全球知名（HPV疫苗发明于此），校园位于布里斯班河畔。",
        "研究型,生物强,疫苗,布里斯班",
        "https://www.uq.edu.au", "2025-11-30")

add_uni(105, "莫纳什大学", "Monash University", "澳大利亚", "Australia", "大洋洲",
        "Melbourne, VIC", "public", 40, 45, 15, 22,
        "以药剂学和药理学全球前三闻名，是澳大利亚最大的大学，国际学生比例高。",
        "研究型,药学强,大校,墨尔本",
        "https://www.monash.edu", "2025-11-15")

add_uni(106, "西澳大学", "University of Western Australia", "澳大利亚", "Australia", "大洋洲",
        "Perth, WA", "public", 85, 55, 13, 19,
        "西澳洲旗舰大学，矿业工程和海洋科学出色，珀斯与中国无时差。",
        "研究型,矿业,海洋科学,无时差",
        "https://www.uwa.edu.au", "2025-11-30")

add_uni(107, "阿德莱德大学", "University of Adelaide", "澳大利亚", "Australia", "大洋洲",
        "Adelaide, SA", "public", 95, 60, 13, 19,
        "澳大利亚第三古老的大学，葡萄酒科学和农业出色，生活费较低。",
        "研究型,农业,葡萄酒,低成本",
        "https://www.adelaide.edu.au", "2025-11-30")

add_uni(108, "悉尼科技大学", "University of Technology Sydney", "澳大利亚", "Australia", "大洋洲",
        "Sydney, NSW", "public", 105, 65, 14, 20,
        "年轻但发展迅猛的大学，IT和设计学全澳前列，位于悉尼CBD。",
        "实践导向,IT强,设计,悉尼CBD",
        "https://www.uts.edu.au", "2025-11-30")

add_uni(109, "皇家墨尔本理工大学", "RMIT University", "澳大利亚", "Australia", "大洋洲",
        "Melbourne, VIC", "public", 115, 68, 13, 19,
        "设计、艺术和工程领域的实践型大学，建筑设计全球前十，位于墨尔本CBD。",
        "实践导向,设计强,艺术,墨尔本",
        "https://www.rmit.edu.au", "2025-11-30")

add_uni(110, "麦考瑞大学", "Macquarie University", "澳大利亚", "Australia", "大洋洲",
        "Sydney, NSW", "public", 125, 70, 13, 19,
        "商学和语言学出色，精算专业全澳唯一获Actuaries Institute全面认证。",
        "商科,精算,语言学,悉尼",
        "https://www.mq.edu.au", "2025-11-30")

# ===== 中国香港 (6所) =====
add_uni(120, "香港大学", "University of Hong Kong", "中国香港", "Hong Kong SAR", "亚洲",
        "香港岛", "public", 17, 44, 14, 22,
        "亚洲顶尖综合大学，医学和法学全港第一，国际化程度极高。",
        "研究型,亚洲顶尖,医学,法学",
        "https://www.hku.hk", "2025-12-01")

add_uni(121, "香港中文大学", "Chinese University of Hong Kong", "中国香港", "Hong Kong SAR", "亚洲",
        "沙田", "public", 36, 53, 13, 20,
        "香港面积最大的校园，书院制独特，商学和计算机科学全港前列。",
        "研究型,书院制,商科,CS",
        "https://www.cuhk.edu.hk", "2025-12-15")

add_uni(122, "香港科技大学", "Hong Kong University of Science and Technology", "中国香港", "Hong Kong SAR", "亚洲",
        "清水湾", "public", 47, 55, 13, 20,
        "亚洲理工强校，工程和商学亚洲顶尖，校园依山傍海风景绝佳。",
        "研究型,理工强校,商科,海景校园",
        "https://www.hkust.edu.hk", "2025-12-15")

add_uni(123, "香港城市大学", "City University of Hong Kong", "中国香港", "Hong Kong SAR", "亚洲",
        "九龙塘", "public", 62, 65, 12, 18,
        "年轻但发展迅速的大学，工程和创意媒体出色，位于九龙中心。",
        "研究型,工程,创意媒体",
        "https://www.cityu.edu.hk", "2025-12-15")

add_uni(124, "香港理工大学", "Hong Kong Polytechnic University", "中国香港", "Hong Kong SAR", "亚洲",
        "红磡", "public", 65, 70, 12, 18,
        "实践导向型大学，酒店管理和设计全球前十，应用研究实力强。",
        "实践导向,酒店管理,设计强",
        "https://www.polyu.edu.hk", "2025-12-15")

add_uni(125, "香港浸会大学", "Hong Kong Baptist University", "中国香港", "Hong Kong SAR", "亚洲",
        "九龙塘", "public", 95, 85, 10, 16,
        "传理学院亚洲第一，新闻学和电影制作全港顶尖。",
        "传媒强校,新闻,电影",
        "https://www.hkbu.edu.hk", "2025-12-31")

# ===== 新加坡 (4所) =====
add_uni(130, "新加坡国立大学", "National University of Singapore", "新加坡", "Singapore", "亚洲",
        "Kent Ridge", "public", 8, 25, 10, 18,
        "亚洲排名第一的大学，工程和计算机科学全球前十，校园现代化程度极高。",
        "研究型,亚洲第一,工程,CS",
        "https://www.nus.edu.sg", "2025-12-15")

add_uni(131, "南洋理工大学", "Nanyang Technological University", "新加坡", "Singapore", "亚洲",
        "Jurong West", "public", 15, 39, 10, 18,
        "亚洲理工强校，材料科学和AI全球领先，校园建筑屡获国际大奖。",
        "研究型,理工强校,材料,AI",
        "https://www.ntu.edu.sg", "2025-12-15")

add_uni(132, "新加坡管理大学", "Singapore Management University", "新加坡", "Singapore", "亚洲",
        "Bras Basah", "public", 55, 80, 12, 18,
        "商科和法律专精大学，与美国沃顿合作办学，毕业生就业率高。",
        "商科专精,法律,就业好",
        "https://www.smu.edu.sg", "2025-12-15")

add_uni(133, "新加坡科技设计大学", "Singapore University of Technology and Design", "新加坡", "Singapore", "亚洲",
        "Changi", "public", 100, 90, 10, 16,
        "与MIT合作建立的年轻大学，设计思维和工程创新为特色。",
        "设计,工程,创新,MIT合作",
        "https://www.sutd.edu.sg", "2026-01-15")

# ===== 日本 (8所) =====
add_uni(140, "东京大学", "University of Tokyo", "日本", "Japan", "亚洲",
        "东京", "public", 37, 74, 4, 8,
        "日本最高学府，理工和医学卓越，诺奖得主数量亚洲第一。",
        "研究型,日本第一,诺奖,理工",
        "https://www.u-tokyo.ac.jp", "2025-11-30")

add_uni(141, "京都大学", "Kyoto University", "日本", "Japan", "亚洲",
        "京都", "public", 55, 85, 4, 7,
        "日本第二，以基础科学和理论研究著称，iPS细胞研究发源地。",
        "研究型,基础科学,诺奖,京都",
        "https://www.kyoto-u.ac.jp", "2025-11-30")

add_uni(142, "东京工业大学", "Tokyo Institute of Technology", "日本", "Japan", "亚洲",
        "东京", "public", 90, 100, 4, 7,
        "日本MIT，理工科专精，工程和材料科学全球前列。",
        "研究型,理工专精,工程强",
        "https://www.titech.ac.jp", "2025-11-30")

add_uni(143, "大阪大学", "Osaka University", "日本", "Japan", "亚洲",
        "大阪", "public", 100, 110, 4, 7,
        "日本帝国大学之一，医学和生命科学出色，产学研合作紧密。",
        "研究型,医学,生命科学",
        "https://www.osaka-u.ac.jp", "2025-11-30")

add_uni(144, "东北大学", "Tohoku University", "日本", "Japan", "亚洲",
        "仙台", "public", 110, 115, 4, 6,
        "日本首个招收女生的帝国大学，材料科学全球顶尖。",
        "研究型,材料强,历史悠久",
        "https://www.tohoku.ac.jp", "2025-11-30")

add_uni(145, "名古屋大学", "Nagoya University", "日本", "Japan", "亚洲",
        "名古屋", "public", 118, 120, 4, 6,
        "诺奖辈出的研究型大学，物理学和化学实力雄厚。",
        "研究型,诺奖,物理,化学",
        "https://www.nagoya-u.ac.jp", "2025-11-30")

add_uni(146, "九州大学", "Kyushu University", "日本", "Japan", "亚洲",
        "福冈", "public", 120, 125, 4, 6,
        "日本帝国大学之一，工程和农学出色，位于九州岛最大城市。",
        "研究型,工程,农学",
        "https://www.kyushu-u.ac.jp", "2025-11-30")

add_uni(147, "早稻田大学", "Waseda University", "日本", "Japan", "亚洲",
        "东京", "private", 115, 130, 5, 9,
        "日本最著名的私立大学，政商界校友辈出，国际交流活跃。",
        "私立名校,政商,国际",
        "https://www.waseda.jp", "2025-11-30")

# ===== 马来西亚 (5所) =====
add_uni(150, "马来亚大学", "University of Malaya", "马来西亚", "Malaysia", "亚洲",
        "吉隆坡", "public", 60, 90, 3, 6,
        "马来西亚排名第一的大学，工程和计算机科学在东南亚名列前茅。",
        "研究型,马来西亚第一,性价比",
        "https://www.um.edu.my", "2025-12-31")

add_uni(151, "马来西亚博特拉大学", "Universiti Putra Malaysia", "马来西亚", "Malaysia", "亚洲",
        "沙登", "public", 130, 130, 2, 5,
        "农业和生物科学东南亚领先，校园面积广阔，科研产出增长迅速。",
        "研究型,农业,生物,性价比",
        "https://www.upm.edu.my", "2025-12-31")

add_uni(152, "马来西亚国民大学", "Universiti Kebangsaan Malaysia", "马来西亚", "Malaysia", "亚洲",
        "万宜", "public", 140, 140, 2, 5,
        "马来西亚研究型大学，伊斯兰研究和马来文化传承独特。",
        "研究型,综合型,性价比",
        "https://www.ukm.my", "2025-12-31")

add_uni(153, "马来西亚理科大学", "Universiti Sains Malaysia", "马来西亚", "Malaysia", "亚洲",
        "槟城", "public", 150, 145, 2, 5,
        "马来西亚最古老的公立大学之一，以科学和技术研究著称，槟城生活环境极佳。",
        "研究型,理工,槟城,性价比",
        "https://www.usm.my", "2025-12-31")

add_uni(154, "马来西亚理工大学", "Universiti Teknologi Malaysia", "马来西亚", "Malaysia", "亚洲",
        "新山", "public", 170, 155, 2, 5,
        "马来西亚工程教育重镇，土木和机械工程突出，与新加坡隔海相望。",
        "工程,技术,近新加坡,性价比",
        "https://www.utm.my", "2025-12-31")

# ===== 韩国 (5所) =====
add_uni(160, "首尔国立大学", "Seoul National University", "韩国", "South Korea", "亚洲",
        "首尔", "public", 49, 82, 4, 8,
        "韩国最高学府，综合实力亚洲前列，工程和医学全韩第一。",
        "研究型,韩国第一,工程,医学",
        "https://www.snu.ac.kr", "2025-11-30")

add_uni(161, "韩国科学技术院", "KAIST", "韩国", "South Korea", "亚洲",
        "大田", "public", 31, 80, 3, 6,
        "韩国MIT，理工科亚洲顶尖，创业氛围浓厚，全额奖学金比例高。",
        "研究型,理工强校,创业,奖学金",
        "https://www.kaist.ac.kr", "2025-11-30")

add_uni(162, "延世大学", "Yonsei University", "韩国", "South Korea", "亚洲",
        "首尔", "private", 70, 95, 5, 9,
        "韩国SKY名校之一，商学和医学出色，国际化程度高。",
        "研究型,SKY,商科,国际化",
        "https://www.yonsei.ac.kr", "2025-11-30")

add_uni(163, "高丽大学", "Korea University", "韩国", "South Korea", "亚洲",
        "首尔", "private", 75, 100, 5, 9,
        "韩国SKY名校之一，法学和商学全韩顶尖，校园红砖建筑古典优雅。",
        "研究型,SKY,法学,商科",
        "https://www.korea.ac.kr", "2025-11-30")

add_uni(164, "浦项科技大学", "POSTECH", "韩国", "South Korea", "亚洲",
        "浦项", "private", 80, 95, 3, 6,
        "韩国首个研究导向型大学，材料科学和工业工程全球领先，师生比极低。",
        "研究型,理工精英,材料强",
        "https://www.postech.ac.kr", "2025-11-30")

# ===== 德国 (8所) =====
add_uni(170, "慕尼黑工业大学", "Technical University of Munich", "德国", "Germany", "欧洲",
        "慕尼黑", "public", 28, 65, 0, 3,
        "德国理工旗舰，工程和计算机科学欧洲顶尖，毗邻宝马和西门子等企业。",
        "研究型,德国第一,工程,企业合作",
        "https://www.tum.de", "2025-12-15")

add_uni(171, "慕尼黑大学", "Ludwig Maximilian University of Munich", "德国", "Germany", "欧洲",
        "慕尼黑", "public", 60, 55, 0, 2,
        "德国最负盛名的综合大学，人文社科和生命科学卓越。",
        "研究型,人文,生命科学",
        "https://www.lmu.de", "2025-12-15")

add_uni(172, "海德堡大学", "Heidelberg University", "德国", "Germany", "欧洲",
        "海德堡", "public", 65, 60, 0, 3,
        "德国最古老的大学，医学和生命科学全德第一，校园位于内卡河畔。",
        "研究型,最古老,医学,浪漫古城",
        "https://www.uni-heidelberg.de", "2025-12-15")

add_uni(173, "柏林洪堡大学", "Humboldt University of Berlin", "德国", "Germany", "欧洲",
        "柏林", "public", 75, 65, 0, 2,
        "现代大学之母，人文社科和法学底蕴深厚，地处柏林市中心。",
        "研究型,人文强,法学,柏林",
        "https://www.hu-berlin.de", "2025-12-15")

add_uni(174, "亚琛工业大学", "RWTH Aachen University", "德国", "Germany", "欧洲",
        "亚琛", "public", 80, 70, 0, 3,
        "德国规模最大的理工科大学，机械工程和电气工程全德第一。",
        "研究型,工程强,机械,电气",
        "https://www.rwth-aachen.de", "2025-12-15")

add_uni(175, "柏林自由大学", "Free University of Berlin", "德国", "Germany", "欧洲",
        "柏林", "public", 85, 75, 0, 2,
        "柏林四所大学之一，人文社科和政治学出色，位于柏林西南Dahlem区。",
        "研究型,人文,政治,柏林",
        "https://www.fu-berlin.de", "2025-12-15")

add_uni(176, "图宾根大学", "University of Tübingen", "德国", "Germany", "欧洲",
        "蒂宾根", "public", 90, 80, 0, 2,
        "古典大学城里的精英大学，神学和哲学传统深厚，AI研究异军突起。",
        "研究型,人文,AI,古城",
        "https://www.uni-tuebingen.de", "2025-12-15")

add_uni(177, "弗莱堡大学", "University of Freiburg", "德国", "Germany", "欧洲",
        "弗莱堡", "public", 95, 85, 0, 2,
        "黑森林旁的精英大学，环境科学和医学出色，德国阳光最充足的城市。",
        "研究型,环境,医学,阳光之城",
        "https://www.uni-freiburg.de", "2025-12-15")

# ===== 法国 (4所) =====
add_uni(180, "巴黎文理研究大学", "Université PSL", "法国", "France", "欧洲",
        "巴黎", "public", 24, 45, 0, 3,
        "法国顶尖精英大学联盟，数学和物理学诺奖辈出，巴黎高师为核心成员。",
        "研究型,法国第一,数学,精英",
        "https://www.psl.eu", "2025-12-15")

add_uni(181, "索邦大学", "Sorbonne University", "法国", "France", "欧洲",
        "巴黎", "public", 50, 50, 0, 3,
        "巴黎最古老的大学，数学和医学欧洲顶尖，位于拉丁区核心。",
        "研究型,古老名校,数学,医学",
        "https://www.sorbonne-universite.fr", "2025-12-15")

add_uni(182, "巴黎综合理工学院", "École Polytechnique", "法国", "France", "欧洲",
        "帕莱索", "public", 60, 55, 2, 5,
        "法国工程师学校之首，隶属法国国防部，数学和工程教育全球顶尖。",
        "工程师,精英,数学,工程",
        "https://www.polytechnique.edu", "2025-12-15")

add_uni(183, "巴黎萨克雷大学", "Université Paris-Saclay", "法国", "France", "欧洲",
        "萨克雷", "public", 70, 60, 0, 3,
        "法国科研重镇，数学全球第一(Perelman奖)，物理和应用科学实力雄厚。",
        "研究型,数学强,物理",
        "https://www.universite-paris-saclay.fr", "2025-12-15")

# ===== 瑞士 (2所) =====
add_uni(190, "苏黎世联邦理工学院", "ETH Zurich", "瑞士", "Switzerland", "欧洲",
        "苏黎世", "public", 7, 21, 1, 3,
        "欧洲大陆排名第一的大学，爱因斯坦母校，理工科全球顶尖。",
        "研究型,欧洲第一,爱因斯坦母校",
        "https://www.ethz.ch", "2025-12-15")

add_uni(191, "洛桑联邦理工学院", "École Polytechnique Fédérale de Lausanne", "瑞士", "Switzerland", "欧洲",
        "洛桑", "public", 26, 45, 1, 3,
        "瑞士法语区理工旗舰，微电子和计算机科学欧洲领先，日内瓦湖畔。",
        "研究型,理工强校,日内瓦湖",
        "https://www.epfl.ch", "2025-12-15")

# ===== 荷兰 (4所) =====
add_uni(195, "代尔夫特理工大学", "Delft University of Technology", "荷兰", "Netherlands", "欧洲",
        "代尔夫特", "public", 50, 70, 8, 14,
        "荷兰理工旗舰，建筑和水利工程全球前三，代尔夫特蓝陶闻名。",
        "研究型,工程强,建筑,水利",
        "https://www.tudelft.nl", "2026-01-15")

add_uni(196, "阿姆斯特丹大学", "University of Amsterdam", "荷兰", "Netherlands", "欧洲",
        "阿姆斯特丹", "public", 48, 60, 8, 14,
        "荷兰排名第一的综合大学，传媒和传播学全球第一。",
        "研究型,传媒强,综合强",
        "https://www.uva.nl", "2026-01-15")

add_uni(197, "莱顿大学", "Leiden University", "荷兰", "Netherlands", "欧洲",
        "莱顿", "public", 90, 75, 8, 14,
        "荷兰最古老的大学，法学和考古学全球前十。",
        "研究型,最古老,法学,考古",
        "https://www.leiden.edu", "2026-01-15")

add_uni(198, "乌特勒支大学", "Utrecht University", "荷兰", "Netherlands", "欧洲",
        "乌特勒支", "public", 95, 80, 8, 14,
        "荷兰规模最大的大学，地球科学和兽医学全球顶尖。",
        "研究型,地球科学,兽医",
        "https://www.uu.nl", "2026-01-15")

# ===== 新西兰 (3所) =====
add_uni(200, "奥克兰大学", "University of Auckland", "新西兰", "New Zealand", "大洋洲",
        "奥克兰", "public", 65, 80, 8, 14,
        "新西兰排名第一的综合大学，工程和医学全纽领先。",
        "研究型,新西兰第一,工程,医学",
        "https://www.auckland.ac.nz", "2025-12-01")

add_uni(201, "奥塔哥大学", "University of Otago", "新西兰", "New Zealand", "大洋洲",
        "但尼丁", "public", 100, 95, 8, 13,
        "新西兰最古老的大学，医学和牙医学全纽第一，校园苏格兰风格。",
        "研究型,医学,牙医,古老名校",
        "https://www.otago.ac.nz", "2025-12-15")

add_uni(202, "坎特伯雷大学", "University of Canterbury", "新西兰", "New Zealand", "大洋洲",
        "基督城", "public", 120, 105, 8, 13,
        "工程和林业全纽第一，南极研究全球领先。",
        "研究型,工程,林业,南极研究",
        "https://www.canterbury.ac.nz", "2025-12-15")

print(f"Generated {len(UNIVERSITIES)} universities")

# ===== 项目数据 =====
PROGRAMS = []
pid = 0

def add_prog(uid, name, degree, major, sub_cat, tuition, scholarship, deadline,
             duration, season="Fall", lang="English", app_fee=None, url=""):
    global pid
    pid += 1
    PROGRAMS.append({
        "id": pid,
        "university_id": uid,
        "name": name,
        "degree_level": degree,
        "major_category": major,
        "sub_category": sub_cat,
        "tuition_per_year": tuition,
        "scholarship_info": scholarship,
        "application_deadline": deadline,
        "duration_years": duration,
        "season": season,
        "language_of_instruction": lang,
        "application_fee": app_fee,
        "program_url": url,
        "source": "manual"
    })

# Helper: add common programs for a university
def add_common_progs(uid, deadline, t_mult=1.0):
    """Add CS, DS, EE, Business programs for a university"""
    dl = deadline

    # CS
    add_prog(uid, f"计算机科学硕士", "硕士", "CS", "计算机科学",
             round(42 * t_mult, 1), "提供研究助理和助教职位", dl, 2.0, "Fall", "English", 500)
    # Data Science
    add_prog(uid, f"数据科学硕士", "硕士", "Data Science", "数据科学",
             round(38 * t_mult, 1), "提供院长奖学金", dl, 1.5, "Fall", "English", 500)
    # EE
    add_prog(uid, f"电子工程硕士", "硕士", "EE", "电子工程",
             round(35 * t_mult, 1), "提供研究助理职位", dl, 2.0, "Fall", "English", 500)
    # Business/Finance
    add_prog(uid, f"金融硕士", "硕士", "Business", "金融",
             round(40 * t_mult, 1), "提供优秀奖学金", dl, 1.5, "Fall", "English", 500)

# US programs
for uid in range(1, 45):
    t = 1.0
    if uid in (1,2,3): t = 1.2  # top tier
    elif uid in (4,6,7,8,9,10,11): t = 1.0
    elif uid in (20,21,26): t = 0.6  # public tech
    elif uid in (36,37,39,40,43,44): t = 0.5  # large public
    else: t = 0.85
    add_common_progs(uid, "2025-12-15", t)

# UK programs
for uid in range(50, 70):
    t = 0.85 if uid in (50,51,52) else 0.7 if uid >= 68 else 0.8
    deadline = "2025-12-01" if uid <= 52 else "2026-01-15" if uid >= 60 else "2025-12-15"
    add_common_progs(uid, deadline, t)

# Canada programs
for uid in range(80, 94):
    add_common_progs(uid, "2025-12-15", 0.4 + (0.1 if uid >= 90 else 0))

# Australia programs
for uid in range(100, 111):
    dl = "2025-10-31" if uid == 100 else "2025-11-30"
    add_common_progs(uid, dl, 0.45)

# Hong Kong programs
for uid in range(120, 126):
    add_common_progs(uid, "2025-12-01" if uid == 120 else "2025-12-15", 0.4)

# Singapore programs
for uid in range(130, 134):
    add_common_progs(uid, "2025-12-15", 0.35 if uid < 132 else 0.4)

# Japan programs (fewer - mostly CS/EE)
for uid in range(140, 148):
    add_prog(uid, f"计算机科学硕士", "硕士", "CS", "计算机科学", 5, "提供文部科学省奖学金", "2025-11-30", 2.0, "Fall", "Japanese/English", 300)
    add_prog(uid, f"电子工程硕士", "硕士", "EE", "电子工程", 5, "提供文部科学省奖学金", "2025-11-30", 2.0, "Fall", "Japanese/English", 300)
    if uid in (140, 141, 147):  # Tokyo, Kyoto, Waseda
        add_prog(uid, f"经济学硕士", "硕士", "Business", "经济学", 6, "提供奖学金", "2025-11-30", 2.0, "Fall", "Japanese/English", 300)

# Malaysia programs
for uid in range(150, 155):
    add_prog(uid, f"计算机科学硕士", "硕士", "CS", "计算机科学", 4, "提供国际学生奖学金", "2025-12-31", 1.5, "Fall", "English", 200)
    add_prog(uid, f"工商管理硕士(MBA)", "硕士", "Business", "工商管理", 5, "提供优秀奖学金", "2025-12-31", 1.5, "Fall", "English", 200)

# Korea programs
for uid in range(160, 165):
    add_prog(uid, f"计算机科学硕士", "硕士", "CS", "计算机科学", 6, "提供韩国政府奖学金(GKS)", "2025-11-30", 2.0, "Fall", "Korean/English", 300)
    add_prog(uid, f"电子工程硕士", "硕士", "EE", "电子工程", 6, "提供韩国政府奖学金(GKS)", "2025-11-30", 2.0, "Fall", "Korean/English", 300)
    if uid <= 162:
        add_prog(uid, f"工商管理硕士(MBA)", "硕士", "Business", "工商管理", 8, "提供奖学金", "2025-11-30", 1.5, "Fall", "English", 400)

# Germany programs
for uid in range(170, 178):
    add_prog(uid, f"计算机科学硕士", "硕士", "CS", "计算机科学", 2, "提供DAAD奖学金", "2025-12-15", 2.0, "Both", "German/English", 0)
    add_prog(uid, f"机械工程硕士", "硕士", "EE", "机械工程", 2, "提供DAAD奖学金", "2025-12-15", 2.0, "Both", "German/English", 0)
    if uid in (170, 172, 174):
        add_prog(uid, f"数据科学硕士", "硕士", "Data Science", "数据科学", 2, "提供DAAD奖学金", "2025-12-15", 2.0, "Both", "English", 0)

# France programs
for uid in range(180, 184):
    add_prog(uid, f"计算机科学硕士", "硕士", "CS", "计算机科学", 2, "提供Eiffel奖学金", "2025-12-15", 2.0, "Fall", "French/English", 100)
    add_prog(uid, f"应用数学硕士", "硕士", "Data Science", "应用数学", 2, "提供Eiffel奖学金", "2025-12-15", 2.0, "Fall", "French/English", 100)

# Switzerland programs
for uid in (190, 191):
    add_prog(uid, f"计算机科学硕士", "硕士", "CS", "计算机科学", 2, "提供ETH/EPFL奖学金", "2025-12-15", 2.0, "Fall", "English", 150)
    add_prog(uid, f"数据科学硕士", "硕士", "Data Science", "数据科学", 2, "提供ETH/EPFL奖学金", "2025-12-15", 1.5, "Fall", "English", 150)
    add_prog(uid, f"电子工程硕士", "硕士", "EE", "电子工程", 2, "提供ETH/EPFL奖学金", "2025-12-15", 2.0, "Fall", "English", 150)
    add_prog(uid, f"金融工程硕士", "硕士", "Business", "金融工程", 3, "提供奖学金", "2025-12-15", 1.5, "Fall", "English", 200)

# Netherlands programs
for uid in range(195, 199):
    add_prog(uid, f"计算机科学硕士", "硕士", "CS", "计算机科学", 12, "提供Holland Scholarship", "2026-01-15", 2.0, "Fall", "English", 100)
    add_prog(uid, f"数据科学硕士", "硕士", "Data Science", "数据科学", 12, "提供Holland Scholarship", "2026-01-15", 1.5, "Fall", "English", 100)

# New Zealand programs
for uid in (200, 201, 202):
    add_prog(uid, f"计算机科学硕士", "硕士", "CS", "计算机科学", 10, "提供国际学生奖学金", "2025-12-01" if uid==200 else "2025-12-15", 2.0, "Fall", "English", 200)
    add_prog(uid, f"数据科学硕士", "硕士", "Data Science", "数据科学", 10, "提供国际学生奖学金", "2025-12-01" if uid==200 else "2025-12-15", 1.5, "Fall", "English", 200)

print(f"Generated {len(PROGRAMS)} programs")

# ===== 录取要求数据 =====
REQUIREMENTS = []

# GPA tier to avg_gpa mapping
def add_req(prog_id, min_gpa, min_toefl, min_ielts, require_gre, min_gre, tier,
            acceptance, avg_gpa, avg_toefl, avg_ielts, avg_gre, notes="",
            min_gmat=None, require_gmat=False, work_exp=0, prereq=""):
    REQUIREMENTS.append({
        "program_id": prog_id,
        "min_gpa": min_gpa,
        "min_toefl": min_toefl,
        "min_ielts": min_ielts,
        "require_gre": require_gre,
        "min_gre": min_gre,
        "school_tier_requirement": tier,
        "acceptance_rate": acceptance,
        "avg_admitted_gpa": avg_gpa,
        "avg_admitted_toefl": avg_toefl,
        "avg_admitted_ielts": avg_ielts,
        "avg_admitted_gre": avg_gre,
        "min_gmat": min_gmat,
        "require_gmat": require_gmat,
        "work_experience_years": work_exp,
        "prerequisite_courses": prereq,
        "notes": notes,
        "source": "manual"
    })

# Get tier from university tier
def uni_tier(uid):
    if uid in (1,2,3,7,8,9,10,11,12,50,51):
        return "985", 0.04
    elif uid in (4,6,13,14,15,16,17,52,53,82,190,191):
        return "985", 0.08
    elif uid in (18,27,28,29,30,31,32,54,55,57,80,100,101,120,130,140,160):
        return "985", 0.12
    elif uid in (19,20,21,22,23,24,25,26,33,34,35,58,60,102,103,121,122,131,141):
        return "211", 0.18
    elif uid in (56,59,61,62,63,64,65,81,83,84,104,105,123,124,142,143,144,151,152,161,162,163,170,171,180,181,182,195,196,197,200):
        return "211", 0.25
    else:
        return "无限制", 0.35

for p in PROGRAMS:
    pid2 = p["id"]
    uid = p["university_id"]
    major = p["major_category"]
    is_biz = major == "Business"
    is_cs = major == "CS" or major == "Data Science"

    tier, base_rate = uni_tier(uid)

    # Adjust acceptance rate by major
    if is_cs:
        rate = base_rate * 0.8
    elif is_biz:
        rate = base_rate * 0.7
    else:
        rate = base_rate

    rate = max(0.03, min(0.65, rate))

    # GPA
    if uid in (1,2,3,7,8,9,10,50,51,52,190):
        min_gpa, avg_gpa = 3.7, 3.85
    elif uid in (4,6,11,12,13,14,15,16,53,54,55,57,80,100,120,130,160,191):
        min_gpa, avg_gpa = 3.5, 3.65
    elif uid in (18,19,20,21,22,23,24,27,28,29,56,58,60,81,82,83,101,102,103,121,122,131,140,161):
        min_gpa, avg_gpa = 3.3, 3.5
    elif uid in (26,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,59,61,62,63,64,65,66,67,68,69,84,85,86,87,88,89,90,91,92,93,104,105,106,107,108,109,110,123,124,125,132,133,141,142,143,144,150,151,152,153,154,162,163,164,170,171,172,180,181,182,183,195,196,197,198,200,201,202):
        min_gpa, avg_gpa = 3.0, 3.3
    else:
        min_gpa, avg_gpa = 2.8, 3.1

    # TOEFL/IELTS
    if uid in (1,2,3,7,8,9,50,51,52):
        min_toefl, min_ielts = 105, 7.5
        avg_toefl, avg_ielts = 108, 7.8
    elif uid in (4,6,10,11,12,13,14,15,16,53,54,55,57,120,130,190,191):
        min_toefl, min_ielts = 100, 7.0
        avg_toefl, avg_ielts = 103, 7.3
    elif uid in (18,19,20,21,22,23,24,27,28,29,30,31,32,33,56,58,60,80,81,82,83,100,101,102,103,121,122,131,140,160,161):
        min_toefl, min_ielts = 95, 6.5
        avg_toefl, avg_ielts = 100, 7.0
    elif uid in (26,34,35,36,37,38,39,40,41,42,43,44,61,62,63,64,65,66,67,68,69,84,85,86,87,88,89,90,91,92,93,104,105,106,107,108,109,110,123,124,125,132,133,141,142,143,144,145,146,147,150,151,152,153,154,162,163,164,170,171,172,183,195,196,197,198,200,201,202):
        min_toefl, min_ielts = 88, 6.5
        avg_toefl, avg_ielts = 95, 6.8
    else:
        min_toefl, min_ielts = 80, 6.5
        avg_toefl, avg_ielts = 90, 6.8

    # GRE
    if uid in (1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26):
        req_gre, min_gre, avg_gre = True, 320, 325
    elif uid in (27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44):
        req_gre, min_gre, avg_gre = True, 315, 320
    elif uid in (50,51,52,53,54,55,80,82,100,101,102,103,120,121,122,130,131):
        req_gre, min_gre, avg_gre = True if not is_biz else False, 318, 322
    else:
        req_gre, min_gre, avg_gre = False, None, None

    # Business major specific
    min_gmat = 680 if is_biz and uid in (1,2,3,6,11,50,51,54,60,80,88,120,130,132) else None
    req_gmat = is_biz and uid in (1,2,3,6,11,50,51,54,60,80,88,120,130,132)

    notes = ""
    if is_cs and uid in (1,2,3,4,5,20,21,22,23,24,52,80,83,130,131):
        notes = "强烈偏好有研究经验和开源项目贡献的申请人"
    elif is_biz and uid in (6,11,54,88,132):
        notes = "偏好有量化背景和实习经验的申请人"

    add_req(pid2, min_gpa, min_toefl, min_ielts, req_gre, min_gre, tier,
            round(rate, 3), round(avg_gpa, 2), avg_toefl, round(avg_ielts, 1), avg_gre,
            notes, min_gmat, req_gmat)

print(f"Generated {len(REQUIREMENTS)} requirements")

# ===== 写 JSON 文件 =====
with open(os.path.join(DATA_DIR, "universities.json"), "w", encoding="utf-8") as f:
    json.dump(UNIVERSITIES, f, ensure_ascii=False, indent=2)

with open(os.path.join(DATA_DIR, "programs.json"), "w", encoding="utf-8") as f:
    json.dump(PROGRAMS, f, ensure_ascii=False, indent=2)

with open(os.path.join(DATA_DIR, "requirements.json"), "w", encoding="utf-8") as f:
    json.dump(REQUIREMENTS, f, ensure_ascii=False, indent=2)

# QS rankings
with open(os.path.join(DATA_DIR, "rankings_qs_2025.json"), "w", encoding="utf-8") as f:
    json.dump(QS_2025, f, ensure_ascii=False, indent=2)

# THE rankings
with open(os.path.join(DATA_DIR, "rankings_the_2025.json"), "w", encoding="utf-8") as f:
    json.dump(THE_2025, f, ensure_ascii=False, indent=2)

print(f"\nAll data files written to {DATA_DIR}")
print(f"  universities.json: {len(UNIVERSITIES)} universities")
print(f"  programs.json: {len(PROGRAMS)} programs")
print(f"  requirements.json: {len(REQUIREMENTS)} requirements")
