from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import ScheduledPost
from ..schemas import ScheduleOut

router = APIRouter()


@router.get("/scheduled", response_model=list[ScheduleOut])
def list_scheduled(db: Session = Depends(get_db)):
    items = db.query(ScheduledPost).order_by(ScheduledPost.scheduled_for.asc()).all()
    return items
