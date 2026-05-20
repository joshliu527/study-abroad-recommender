"""教育部涉外监管信息网爬虫 — 获取中国教育部认可的外国大学名单

数据来源: https://jsj.moe.gov.cn/
该网站按国家列出教育部认可的外国高等院校，是留学回国学历认证的权威依据。

爬取策略:
1. 获取国家列表页面
2. 逐个国家爬取大学名单
3. 提取学校中英文名称、官网链接
"""

import re
import logging
from typing import Optional
from bs4 import BeautifulSoup

from .base import BaseCrawler

logger = logging.getLogger(__name__)

# 教育部涉外监管信息网 — 各国大学名单入口
JSJ_BASE = "https://jsj.moe.gov.cn"

# 已知的国家列表页面（按大洲分）
COUNTRY_PAGES = {
    "美国": f"{JSJ_BASE}/n1/12018.html",
    "英国": f"{JSJ_BASE}/n1/12019.html",
    "加拿大": f"{JSJ_BASE}/n1/12020.html",
    "澳大利亚": f"{JSJ_BASE}/n1/12021.html",
    "新加坡": f"{JSJ_BASE}/n1/12022.html",
    "日本": f"{JSJ_BASE}/n1/12023.html",
    "韩国": f"{JSJ_BASE}/n1/12024.html",
    "德国": f"{JSJ_BASE}/n1/12025.html",
    "法国": f"{JSJ_BASE}/n1/12026.html",
    "新西兰": f"{JSJ_BASE}/n1/12027.html",
}


class JSJCrawler(BaseCrawler):
    """教育部涉外监管信息网爬虫

    用法:
        crawler = JSJCrawler()
        universities = crawler.fetch_all()  # 获取所有国家认可大学
        或
        unis = crawler.fetch_country("美国")  # 获取单个国家
    """

    source = "crawler"
    min_delay = 3.0  # 政府网站，态度友好但慢速访问

    def fetch_country(self, country: str) -> list[dict]:
        """获取某个国家的认可大学列表

        返回格式:
            [{"name_cn": "", "name_en": "", "country": "", "website": ""}, ...]
        """
        url = COUNTRY_PAGES.get(country)
        if not url:
            logger.warning(f"No JSJ page known for country: {country}")
            return []

        resp = self.get(url)
        if resp is None:
            return []

        return self._parse_university_list(resp.text, country)

    def fetch_all(self) -> list[dict]:
        """获取所有国家的认可大学列表"""
        results = []
        for country in COUNTRY_PAGES:
            logger.info(f"Fetching JSJ list for: {country}")
            unis = self.fetch_country(country)
            results.extend(unis)
            logger.info(f"  -> {len(unis)} universities found")
        return results

    def _parse_university_list(self, html: str, country: str) -> list[dict]:
        """解析教育部页面的大学列表

        页面结构通常是 <table> 或 <ul> 列表，包含学校中英文名称
        """
        soup = BeautifulSoup(html, "html.parser")
        universities = []

        # 尝试多种常见的页面结构
        # 结构 1: <table> 表格
        for row in soup.select("table tr"):
            cells = row.find_all("td")
            if len(cells) >= 2:
                name_cn = self._clean_text(cells[0].get_text())
                name_en = self._clean_text(cells[1].get_text()) if len(cells) > 1 else ""
                if name_cn and len(name_cn) > 2:
                    universities.append({
                        "name_cn": name_cn,
                        "name_en": name_en,
                        "country": country,
                        "website": "",
                        "source": self.source,
                    })

        # 结构 2: <ul>/<ol> 列表
        if not universities:
            for li in soup.select("ul li, ol li"):
                text = self._clean_text(li.get_text())
                if text and len(text) > 3:
                    # 尝试分离中英文名
                    name_cn, name_en = self._split_cn_en(text)
                    universities.append({
                        "name_cn": name_cn,
                        "name_en": name_en,
                        "country": country,
                        "website": "",
                        "source": self.source,
                    })

        # 结构 3: <div> 或 <p> 容器
        if not universities:
            for div in soup.select("div.content p, div.article p"):
                text = self._clean_text(div.get_text())
                if text and len(text) > 3 and not text.startswith("<"):
                    name_cn, name_en = self._split_cn_en(text)
                    universities.append({
                        "name_cn": name_cn or text,
                        "name_en": name_en,
                        "country": country,
                        "website": "",
                        "source": self.source,
                    })

        return universities

    def _split_cn_en(self, text: str) -> tuple[str, str]:
        """从混合文本中分离中英文名称，如 '哈佛大学 (Harvard University)' -> ('哈佛大学', 'Harvard University')"""
        # 括号分离
        match = re.match(r"(.+?)\s*[\(（](.+?)[\)）]\s*$", text)
        if match:
            cn = match.group(1).strip()
            en = match.group(2).strip()
            # 判断哪个是中文
            if re.search(r"[一-鿿]", cn):
                return cn, en
            return en, cn

        # 纯中文 or 纯英文
        if re.search(r"[一-鿿]", text):
            return text, ""
        return "", text

    @staticmethod
    def _clean_text(text: str) -> str:
        return re.sub(r"\s+", " ", text).strip()
