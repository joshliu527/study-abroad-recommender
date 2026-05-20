"""爬虫基础类 — 限速、UA 轮换、重试、日志"""

import time
import random
import logging
from datetime import datetime, timezone
from typing import Optional

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

logger = logging.getLogger(__name__)

# 礼貌的 User-Agent 池
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_5) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
]


class BaseCrawler:
    """所有爬虫的基类，提供限速、重试、会话管理。

    使用方式:
        class MyCrawler(BaseCrawler):
            source = "crawler"
            def fetch_universities(self): ...
    """

    source: str = "crawler"
    min_delay: float = 2.0       # 请求间最小延迟（秒）
    max_delay: float = 5.0       # 请求间最大延迟（秒）
    max_retries: int = 3         # 最大重试次数
    timeout: int = 30            # 请求超时（秒）

    def __init__(self):
        self.session = self._build_session()
        self._last_request_time = 0.0

    def _build_session(self) -> requests.Session:
        s = requests.Session()
        retry_strategy = Retry(
            total=self.max_retries,
            backoff_factor=1.0,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET"],
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        s.mount("https://", adapter)
        s.mount("http://", adapter)
        return s

    def _random_ua(self) -> str:
        return random.choice(USER_AGENTS)

    def _respectful_delay(self):
        """确保两次请求之间至少有 min_delay 秒间隔"""
        elapsed = time.time() - self._last_request_time
        if elapsed < self.min_delay:
            sleep_time = self.min_delay - elapsed + random.uniform(0, self.max_delay - self.min_delay)
            logger.debug(f"Rate limiting: sleeping {sleep_time:.1f}s")
            time.sleep(sleep_time)
        self._last_request_time = time.time()

    def get(self, url: str, **kwargs) -> Optional[requests.Response]:
        """带 UA 轮换、延迟和重试的 GET 请求"""
        self._respectful_delay()
        headers = kwargs.pop("headers", {})
        headers.setdefault("User-Agent", self._random_ua())
        headers.setdefault("Accept", "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8")
        headers.setdefault("Accept-Language", "zh-CN,zh;q=0.9,en;q=0.8")
        try:
            resp = self.session.get(url, headers=headers, timeout=self.timeout, **kwargs)
            resp.raise_for_status()
            return resp
        except requests.RequestException as e:
            logger.error(f"GET {url} failed: {e}")
            return None

    def get_json(self, url: str, **kwargs) -> Optional[dict]:
        """GET 并解析 JSON 响应"""
        resp = self.get(url, **kwargs)
        if resp is None:
            return None
        try:
            return resp.json()
        except ValueError as e:
            logger.error(f"JSON parse error for {url}: {e}")
            return None

    @staticmethod
    def now():
        return datetime.now(timezone.utc)
