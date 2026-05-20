"""US News 全球大学排名爬虫

数据来源: https://www.usnews.com/education/best-global-universities/rankings

策略（与 QS 爬虫类似）:
1. 尝试在线抓取
2. 回退到预置静态 Top 50 数据
"""

import json
import logging
from typing import Optional
from bs4 import BeautifulSoup

from .base import BaseCrawler

logger = logging.getLogger(__name__)

USNEWS_URL = "https://www.usnews.com/education/best-global-universities/rankings"

# US News 2024-2025 全球大学排名 Top 50 预置数据
USNEWS_TOP50_FALLBACK = [
    {"rank": 1, "name_en": "Harvard University", "country": "United States"},
    {"rank": 2, "name_en": "Massachusetts Institute of Technology (MIT)", "country": "United States"},
    {"rank": 3, "name_en": "Stanford University", "country": "United States"},
    {"rank": 4, "name_en": "University of California, Berkeley", "country": "United States"},
    {"rank": 5, "name_en": "University of Oxford", "country": "United Kingdom"},
    {"rank": 6, "name_en": "University of Cambridge", "country": "United Kingdom"},
    {"rank": 7, "name_en": "University of Washington Seattle", "country": "United States"},
    {"rank": 8, "name_en": "Columbia University", "country": "United States"},
    {"rank": 9, "name_en": "Yale University", "country": "United States"},
    {"rank": 10, "name_en": "University College London (UCL)", "country": "United Kingdom"},
    {"rank": 11, "name_en": "University of California, Los Angeles (UCLA)", "country": "United States"},
    {"rank": 12, "name_en": "Johns Hopkins University", "country": "United States"},
    {"rank": 13, "name_en": "Imperial College London", "country": "United Kingdom"},
    {"rank": 14, "name_en": "University of Pennsylvania", "country": "United States"},
    {"rank": 15, "name_en": "University of California, San Francisco", "country": "United States"},
    {"rank": 16, "name_en": "Princeton University", "country": "United States"},
    {"rank": 17, "name_en": "University of Michigan", "country": "United States"},
    {"rank": 18, "name_en": "University of Toronto", "country": "Canada"},
    {"rank": 19, "name_en": "Cornell University", "country": "United States"},
    {"rank": 20, "name_en": "University of Chicago", "country": "United States"},
    {"rank": 21, "name_en": "ETH Zurich", "country": "Switzerland"},
    {"rank": 22, "name_en": "University of California, San Diego", "country": "United States"},
    {"rank": 23, "name_en": "Duke University", "country": "United States"},
    {"rank": 24, "name_en": "Northwestern University", "country": "United States"},
    {"rank": 25, "name_en": "National University of Singapore", "country": "Singapore"},
    {"rank": 26, "name_en": "University of Melbourne", "country": "Australia"},
    {"rank": 27, "name_en": "University of Sydney", "country": "Australia"},
    {"rank": 28, "name_en": "Carnegie Mellon University", "country": "United States"},
    {"rank": 29, "name_en": "Tsinghua University", "country": "China"},
    {"rank": 30, "name_en": "New York University", "country": "United States"},
    {"rank": 31, "name_en": "University of Edinburgh", "country": "United Kingdom"},
    {"rank": 32, "name_en": "University of British Columbia", "country": "Canada"},
    {"rank": 33, "name_en": "Peking University", "country": "China"},
    {"rank": 34, "name_en": "King's College London", "country": "United Kingdom"},
    {"rank": 35, "name_en": "University of Queensland", "country": "Australia"},
    {"rank": 36, "name_en": "McGill University", "country": "Canada"},
    {"rank": 37, "name_en": "University of Copenhagen", "country": "Denmark"},
    {"rank": 38, "name_en": "University of Amsterdam", "country": "Netherlands"},
    {"rank": 39, "name_en": "Nanyang Technological University", "country": "Singapore"},
    {"rank": 40, "name_en": "University of Texas at Austin", "country": "United States"},
    {"rank": 41, "name_en": "Karolinska Institute", "country": "Sweden"},
    {"rank": 42, "name_en": "University of Munich (LMU)", "country": "Germany"},
    {"rank": 43, "name_en": "University of North Carolina Chapel Hill", "country": "United States"},
    {"rank": 44, "name_en": "University of Hong Kong", "country": "Hong Kong SAR"},
    {"rank": 45, "name_en": "Monash University", "country": "Australia"},
    {"rank": 46, "name_en": "Universite de Paris", "country": "France"},
    {"rank": 47, "name_en": "Heidelberg University", "country": "Germany"},
    {"rank": 48, "name_en": "University of Zurich", "country": "Switzerland"},
    {"rank": 49, "name_en": "KU Leuven", "country": "Belgium"},
    {"rank": 50, "name_en": "Australian National University", "country": "Australia"},
]


class USNewsCrawler(BaseCrawler):
    """US News 排名爬虫

    用法:
        crawler = USNewsCrawler()
        rankings = crawler.fetch_rankings(top_n=50)
    """

    source = "crawler"
    min_delay = 3.0

    def fetch_rankings(self, top_n: int = 50, use_fallback: bool = True) -> list[dict]:
        online = self._fetch_online(top_n)
        if online:
            return online

        if use_fallback:
            logger.warning("US News online fetch failed; using fallback static data")
            return [
                {"usnews_ranking": item["rank"], "name_en": item["name_en"], "country": item["country"]}
                for item in USNEWS_TOP50_FALLBACK[:top_n]
            ]

        return []

    def _fetch_online(self, top_n: int) -> list[dict]:
        resp = self.get(USNEWS_URL)
        if resp is None:
            return []

        soup = BeautifulSoup(resp.text, "html.parser")
        results = []

        # 解析排名行
        for row in soup.select("[data-test-id='ranking-row'], .ranking__row, .rankings-list__item"):
            if len(results) >= top_n:
                break
            rank_el = row.select_one("[class*='rank'], [class*='position']")
            name_el = row.select_one("h3, [class*='name'], [class*='title']")
            country_el = row.select_one("[class*='country'], [class*='location']")
            if rank_el and name_el:
                try:
                    rank = int(rank_el.get_text().strip().lstrip("#"))
                    results.append({
                        "usnews_ranking": rank,
                        "name_en": name_el.get_text().strip(),
                        "country": country_el.get_text().strip() if country_el else "",
                    })
                except (ValueError, AttributeError):
                    continue

        return results
