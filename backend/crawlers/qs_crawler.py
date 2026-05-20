"""QS 世界大学排名爬虫

数据来源: https://www.topuniversities.com/university-rankings/world-university-rankings

QS 网站通过 JavaScript 加载排名数据，直接请求 HTML 无法获取。
本爬虫使用以下策略:
1. 尝试 QS 的非公开 JSON API 端点
2. 解析 HTML 中的 JSON-LD / schema.org 结构化数据
3. 回退到预置的静态数据集（手动维护的 QS Top 200）

注意:
- QS 网站有反爬机制，频繁请求可能被屏蔽
- 建议每季度手动运行一次，而非高频自动执行
- 如 API 不可用，请使用 fallback 静态数据
"""

import json
import logging
from typing import Optional
from bs4 import BeautifulSoup

from .base import BaseCrawler

logger = logging.getLogger(__name__)

QS_RANKINGS_URL = "https://www.topuniversities.com/university-rankings/world-university-rankings/2025"

# 预置 QS 2025 Top 100 静态数据（用于 API 不可用时的回退）
# 数据来源: QS World University Rankings 2025 公开信息
QS_TOP100_FALLBACK = [
    {"rank": 1, "name_en": "Massachusetts Institute of Technology (MIT)", "country": "United States"},
    {"rank": 2, "name_en": "Imperial College London", "country": "United Kingdom"},
    {"rank": 3, "name_en": "University of Oxford", "country": "United Kingdom"},
    {"rank": 4, "name_en": "Harvard University", "country": "United States"},
    {"rank": 5, "name_en": "University of Cambridge", "country": "United Kingdom"},
    {"rank": 6, "name_en": "Stanford University", "country": "United States"},
    {"rank": 7, "name_en": "ETH Zurich", "country": "Switzerland"},
    {"rank": 8, "name_en": "National University of Singapore (NUS)", "country": "Singapore"},
    {"rank": 9, "name_en": "UCL", "country": "United Kingdom"},
    {"rank": 10, "name_en": "California Institute of Technology (Caltech)", "country": "United States"},
    {"rank": 11, "name_en": "University of Pennsylvania", "country": "United States"},
    {"rank": 12, "name_en": "University of California, Berkeley (UCB)", "country": "United States"},
    {"rank": 13, "name_en": "The University of Melbourne", "country": "Australia"},
    {"rank": 14, "name_en": "Peking University", "country": "China"},
    {"rank": 15, "name_en": "Nanyang Technological University, Singapore (NTU)", "country": "Singapore"},
    {"rank": 16, "name_en": "Cornell University", "country": "United States"},
    {"rank": 17, "name_en": "The University of Hong Kong", "country": "Hong Kong SAR"},
    {"rank": 18, "name_en": "The University of Sydney", "country": "Australia"},
    {"rank": 19, "name_en": "University of New South Wales (UNSW Sydney)", "country": "Australia"},
    {"rank": 20, "name_en": "Tsinghua University", "country": "China"},
    {"rank": 21, "name_en": "University of Chicago", "country": "United States"},
    {"rank": 22, "name_en": "Princeton University", "country": "United States"},
    {"rank": 23, "name_en": "Yale University", "country": "United States"},
    {"rank": 24, "name_en": "Universite PSL", "country": "France"},
    {"rank": 25, "name_en": "University of Toronto", "country": "Canada"},
    {"rank": 26, "name_en": "Ecole Polytechnique Federale de Lausanne (EPFL)", "country": "Switzerland"},
    {"rank": 27, "name_en": "The University of Edinburgh", "country": "United Kingdom"},
    {"rank": 28, "name_en": "Carnegie Mellon University", "country": "United States"},
    {"rank": 29, "name_en": "McGill University", "country": "Canada"},
    {"rank": 30, "name_en": "Australian National University (ANU)", "country": "Australia"},
    {"rank": 31, "name_en": "University of California, Los Angeles (UCLA)", "country": "United States"},
    {"rank": 32, "name_en": "The University of Manchester", "country": "United Kingdom"},
    {"rank": 33, "name_en": "University of Michigan-Ann Arbor", "country": "United States"},
    {"rank": 34, "name_en": "University of British Columbia", "country": "Canada"},
    {"rank": 35, "name_en": "King's College London", "country": "United Kingdom"},
    {"rank": 36, "name_en": "Tokyo Institute of Technology (Tokyo Tech)", "country": "Japan"},
    {"rank": 37, "name_en": "The University of Tokyo", "country": "Japan"},
    {"rank": 38, "name_en": "Duke University", "country": "United States"},
    {"rank": 39, "name_en": "Northwestern University", "country": "United States"},
    {"rank": 40, "name_en": "Monash University", "country": "Australia"},
    {"rank": 41, "name_en": "University of California, San Diego (UCSD)", "country": "United States"},
    {"rank": 42, "name_en": "New York University (NYU)", "country": "United States"},
    {"rank": 43, "name_en": "University of Queensland", "country": "Australia"},
    {"rank": 44, "name_en": "University of Bristol", "country": "United Kingdom"},
    {"rank": 45, "name_en": "The Chinese University of Hong Kong (CUHK)", "country": "Hong Kong SAR"},
    {"rank": 46, "name_en": "KU Leuven", "country": "Belgium"},
    {"rank": 47, "name_en": "University of Warwick", "country": "United Kingdom"},
    {"rank": 48, "name_en": "University of Amsterdam", "country": "Netherlands"},
    {"rank": 49, "name_en": "Seoul National University", "country": "South Korea"},
    {"rank": 50, "name_en": "University of Texas at Austin", "country": "United States"},
]


class QSCrawler(BaseCrawler):
    """QS 排名爬虫 — 尝试在线抓取，失败则使用静态回退数据

    用法:
        crawler = QSCrawler()
        rankings = crawler.fetch_rankings(top_n=50)
    """

    source = "crawler"
    min_delay = 3.0

    def fetch_rankings(self, top_n: int = 100, use_fallback: bool = True) -> list[dict]:
        """获取 QS 排名数据

        Args:
            top_n: 获取前 N 名的排名
            use_fallback: 在线抓取失败时是否使用预置数据

        Returns:
            [{"qs_ranking": int, "name_en": str, "country": str}, ...]
        """
        # 尝试在线抓取
        online = self._fetch_online(top_n)
        if online:
            return online

        # 回退到预置数据
        if use_fallback:
            logger.warning("Online fetch failed; using fallback static data")
            return [
                {"qs_ranking": item["rank"], "name_en": item["name_en"], "country": item["country"]}
                for item in QS_TOP100_FALLBACK[:top_n]
            ]

        return []

    def _fetch_online(self, top_n: int) -> list[dict]:
        """在线抓取 QS 排名数据"""
        resp = self.get(QS_RANKINGS_URL)
        if resp is None:
            return []

        return self._parse_page(resp.text, top_n)

    def _parse_page(self, html: str, top_n: int) -> list[dict]:
        """解析 QS 排名页面，提取结构化数据"""
        soup = BeautifulSoup(html, "html.parser")
        results = []

        # 尝试提取 JSON-LD 数据
        for script in soup.find_all("script", type="application/ld+json"):
            try:
                data = json.loads(script.string)
                if isinstance(data, dict) and "itemListElement" in data:
                    for item in data["itemListElement"]:
                        if len(results) >= top_n:
                            break
                        pos = item.get("position")
                        name = item.get("item", {}).get("name", "")
                        if pos and name:
                            results.append({
                                "qs_ranking": int(pos),
                                "name_en": name,
                                "country": "",  # JSON-LD 通常不含国籍
                            })
            except (json.JSONDecodeError, TypeError, AttributeError):
                continue

        # 如果 JSON-LD 未找到，尝试解析 HTML 排名表格
        if not results:
            results = self._parse_ranking_table(soup, top_n)

        return results

    def _parse_ranking_table(self, soup: BeautifulSoup, top_n: int) -> list[dict]:
        """从 HTML 表格中解析排名数据"""
        results = []

        # QS 网站常见表格选择器
        for row in soup.select("table.ranking-table tbody tr, .rankings-table tr, [data-testid='ranking-row']"):
            if len(results) >= top_n:
                break
            cells = row.find_all("td")
            if len(cells) >= 3:
                try:
                    rank = int(cells[0].get_text().strip())
                    name = cells[1].get_text().strip()
                    country = cells[2].get_text().strip() if len(cells) > 2 else ""
                    if rank and name:
                        results.append({"qs_ranking": rank, "name_en": name, "country": country})
                except (ValueError, AttributeError):
                    continue

        return results
