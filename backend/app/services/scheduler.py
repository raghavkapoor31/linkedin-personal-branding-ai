from __future__ import annotations
from datetime import datetime, timezone
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from sqlalchemy.orm import Session
from ..db import SessionLocal
from ..models import ScheduledPost, ContentItem, User
from .linkedin import post_text_update


scheduler = BackgroundScheduler()


def _process_due_posts() -> None:
    db: Session = SessionLocal()
    try:
        now = datetime.now(timezone.utc)
        due: list[ScheduledPost] = (
            db.query(ScheduledPost)
            .filter(ScheduledPost.status == "scheduled")
            .filter(ScheduledPost.scheduled_for <= now)
            .all()
        )
        for job in due:
            content: ContentItem = job.content
            user: User = content.user
            if not user or not user.token:
                job.status = "failed"
                continue
            try:
                post_id = post_text_update(user.token.access_token, user.linkedin_member_urn, content.body)
                job.status = "posted"
                job.platform_post_id = post_id
            except Exception:
                job.status = "failed"
        db.commit()
    finally:
        db.close()


scheduler.add_job(_process_due_posts, IntervalTrigger(seconds=60), id="scheduled-poster", replace_existing=True)
