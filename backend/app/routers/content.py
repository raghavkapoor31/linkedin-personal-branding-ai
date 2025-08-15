from __future__ import annotations
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import User, ContentItem, ScheduledPost
from ..schemas import ContentGenerateRequest, ContentOut, ScheduleRequest, ScheduleOut
from ..agent.content_agent import get_content_agent

router = APIRouter()


@router.post("/generate", response_model=ContentOut)
def generate_content(payload: ContentGenerateRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    agent = get_content_agent()
    role = user.interests or "professional"
    industry = "technology"
    brand_voice = user.brand_voice or "Clear, practical, evidence-based"

    body, title, _topic = agent.generate(
        role=role, industry=industry, brand_voice=brand_voice, topic=payload.topic, post_format=payload.format, language=payload.language
    )

    content = ContentItem(user_id=user.id, title=title, body=body, format=payload.format, language=payload.language)
    db.add(content)
    db.commit()
    db.refresh(content)
    return content


@router.post("/{content_id}/schedule", response_model=ScheduleOut)
def schedule_post(content_id: int, payload: ScheduleRequest, db: Session = Depends(get_db)):
    content = db.query(ContentItem).filter(ContentItem.id == content_id).first()
    if not content:
        raise HTTPException(status_code=404, detail="Content not found")

    if payload.scheduled_for <= datetime.utcnow():
        raise HTTPException(status_code=400, detail="scheduled_for must be in the future (UTC)")

    sched = ScheduledPost(content_id=content.id, scheduled_for=payload.scheduled_for)
    db.add(sched)
    db.commit()
    db.refresh(sched)
    return sched


@router.post("/{content_id}/post-now", response_model=ScheduleOut)
def post_now(content_id: int, db: Session = Depends(get_db)):
    content = db.query(ContentItem).filter(ContentItem.id == content_id).first()
    if not content:
        raise HTTPException(status_code=404, detail="Content not found")

    sched = ScheduledPost(content_id=content.id, scheduled_for=datetime.utcnow(), status="scheduled")
    db.add(sched)
    db.commit()
    db.refresh(sched)
    return sched
