from __future__ import annotations
from datetime import datetime
from typing import Optional, Literal
from pydantic import BaseModel, Field


class UserCreate(BaseModel):
    email: Optional[str] = None
    name: Optional[str] = None
    brand_voice: Optional[str] = None
    interests: Optional[str] = None


class UserOut(BaseModel):
    id: int
    email: Optional[str]
    name: Optional[str]
    linkedin_member_urn: Optional[str]
    brand_voice: Optional[str]
    interests: Optional[str]

    class Config:
        from_attributes = True


class ContentGenerateRequest(BaseModel):
    user_id: int
    topic: Optional[str] = None
    format: Literal["text", "article", "carousel"] = "text"
    language: str = "en"


class ContentOut(BaseModel):
    id: int
    user_id: int
    title: Optional[str]
    body: str
    hashtags: Optional[str]
    format: str
    language: str
    created_at: datetime

    class Config:
        from_attributes = True


class ScheduleRequest(BaseModel):
    scheduled_for: datetime = Field(description="ISO8601 in UTC")


class ScheduleOut(BaseModel):
    id: int
    content_id: int
    scheduled_for: datetime
    status: str
    platform_post_id: Optional[str]

    class Config:
        from_attributes = True


class AnalyticsOut(BaseModel):
    total_posts: int
    posted: int
    scheduled: int
    failed: int
    total_likes: int
    total_comments: int
    total_shares: int
    total_impressions: int
