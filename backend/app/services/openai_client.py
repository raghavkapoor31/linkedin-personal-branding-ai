from __future__ import annotations
from typing import Optional
from openai import OpenAI
from ..config import settings


class OpenAIClient:
    def __init__(self, api_key: Optional[str] = None) -> None:
        self.client = OpenAI(api_key=api_key or settings.openai_api_key)

    def generate_post(self, *, role: str, industry_context: str, brand_voice: str, topic: Optional[str], post_format: str, language: str) -> tuple[str, Optional[str]]:
        system_prompt = (
            "You are a LinkedIn content strategist and copywriter. "
            "Write concise, high-signal posts that drive saves and comments."
        )
        user_prompt = f"""
Role: {role}
Industry context: {industry_context}
Brand voice: {brand_voice}
Topic: {topic or 'choose a timely, high-signal topic for the role'}
Format: {post_format}
Language: {language}

Constraints:
- Hook in first line, punchy.
- 5-10 short lines max for text format.
- Include 5-8 relevant hashtags at the end.
- Avoid clichés, no emojis.
- Provide a short title line separately when possible.
"""
        completion = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.7,
        )
        content = completion.choices[0].message.content or ""
        lines = [line.strip() for line in content.splitlines() if line.strip()]
        title: Optional[str] = None
        if lines and len(lines[0]) < 120:
            title = lines[0]
        body = content
        return body, title


def get_openai_client() -> OpenAIClient:
    return OpenAIClient()
