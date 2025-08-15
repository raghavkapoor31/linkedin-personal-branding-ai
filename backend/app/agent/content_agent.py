from __future__ import annotations
from typing import Optional
from ..services.research import fetch_trending_topics
from ..services.openai_client import get_openai_client


class ContentAgent:
    def __init__(self) -> None:
        self.llm = get_openai_client()

    def generate(self, *, role: str, industry: str, brand_voice: str, topic: Optional[str], post_format: str, language: str) -> tuple[str, Optional[str], str]:
        topics = fetch_trending_topics(industry, role)
        chosen_topic = topic or (topics[0] if topics else "industry insight")
        body, maybe_title = self.llm.generate_post(
            role=role,
            industry_context=industry,
            brand_voice=brand_voice,
            topic=chosen_topic,
            post_format=post_format,
            language=language,
        )
        hashtags = "#" + " #".join([
            w.strip().replace(" ", "") for w in [industry, role, "leadership", "careers", "strategy", "AI", "productivity"] if w
        ])
        if hashtags and not body.strip().endswith(hashtags):
            body = f"{body}\n\n{hashtags}"
        return body, maybe_title, chosen_topic


def get_content_agent() -> ContentAgent:
    return ContentAgent()
