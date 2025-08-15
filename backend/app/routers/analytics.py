from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..db import get_db
from ..models import ContentItem, ScheduledPost, PostPerformance
from ..schemas import AnalyticsOut

router = APIRouter()


@router.get("/summary", response_model=AnalyticsOut)
def analytics_summary(db: Session = Depends(get_db)):
    total_posts = db.query(ContentItem).count()
    posted = db.query(ScheduledPost).filter(ScheduledPost.status == "posted").count()
    scheduled = db.query(ScheduledPost).filter(ScheduledPost.status == "scheduled").count()
    failed = db.query(ScheduledPost).filter(ScheduledPost.status == "failed").count()

    totals = db.query(
        func.coalesce(func.sum(PostPerformance.likes), 0),
        func.coalesce(func.sum(PostPerformance.comments), 0),
        func.coalesce(func.sum(PostPerformance.shares), 0),
        func.coalesce(func.sum(PostPerformance.impressions), 0),
    ).one()

    return AnalyticsOut(
        total_posts=total_posts,
        posted=posted,
        scheduled=scheduled,
        failed=failed,
        total_likes=totals[0],
        total_comments=totals[1],
        total_shares=totals[2],
        total_impressions=totals[3],
    )
