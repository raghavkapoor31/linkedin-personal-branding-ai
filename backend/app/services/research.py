from __future__ import annotations
from typing import Optional
import httpx
from ..config import settings


def fetch_trending_topics(industry: Optional[str], role: Optional[str], max_items: int = 5) -> list[str]:
    if not settings.newsapi_api_key:
        # Fallback topics
        base = [
            "AI productivity", "developer tooling", "cloud cost optimization", "data privacy", "platform engineering",
        ]
        return base[:max_items]

    query = (industry or "technology") + (f" {role}" if role else "")
    url = "https://newsapi.org/v2/everything"
    params = {"q": query, "pageSize": max_items, "sortBy": "publishedAt", "language": "en"}
    headers = {"X-Api-Key": settings.newsapi_api_key}
    try:
        with httpx.Client(timeout=10.0) as client:
            resp = client.get(url, params=params, headers=headers)
            resp.raise_for_status()
            data = resp.json()
            topics = []
            for article in data.get("articles", [])[:max_items]:
                title = article.get("title")
                if title:
                    topics.append(title)
            return topics or ["industry insights", "best practices", "market trends"]
    except Exception:
        return ["industry insights", "best practices", "market trends"]
