from __future__ import annotations
from typing import Dict
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import User, LinkedInToken
from ..schemas import UserOut
from ..services.linkedin import build_auth_url, exchange_code_for_token, get_member_urn
from ..config import settings

router = APIRouter()


@router.get("/linkedin/login", response_model=None)
def linkedin_login(state: str = "state", redirect: bool = True):
    if not settings.linkedin_client_id or not settings.linkedin_redirect_uri:
        raise HTTPException(
            status_code=500,
            detail="LinkedIn OAuth is not configured. Set LINKEDIN_CLIENT_ID, LINKEDIN_CLIENT_SECRET, and LINKEDIN_REDIRECT_URI in .env",
        )
    url = build_auth_url(state)
    if redirect:
        return RedirectResponse(url=url, status_code=307)
    return {"auth_url": url}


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
