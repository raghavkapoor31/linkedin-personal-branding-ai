from __future__ import annotations
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import User, LinkedInToken
from ..schemas import UserOut
from ..services.linkedin import build_auth_url, exchange_code_for_token, get_member_urn

router = APIRouter()


@router.get("/linkedin/login")
def linkedin_login(state: str = "state") -> dict[str, str]:
    return {"auth_url": build_auth_url(state)}


@router.get("/linkedin/callback", response_model=UserOut)
def linkedin_callback(code: str = Query(...), state: str = Query("state"), db: Session = Depends(get_db)):
    try:
        access_token, refresh_token, expires_at = exchange_code_for_token(code)
        member_urn = get_member_urn(access_token)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"OAuth failed: {e}")

    user = db.query(User).filter(User.linkedin_member_urn == member_urn).first()
    if not user:
        user = User(linkedin_member_urn=member_urn)
        db.add(user)
        db.commit()
        db.refresh(user)

    token = db.query(LinkedInToken).filter(LinkedInToken.user_id == user.id).first()
    if not token:
        token = LinkedInToken(user_id=user.id, access_token=access_token, refresh_token=refresh_token, expires_at=expires_at)
        db.add(token)
    else:
        token.access_token = access_token
        token.refresh_token = refresh_token
        token.expires_at = expires_at
    db.commit()

    return user
