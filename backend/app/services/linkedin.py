from __future__ import annotations
from typing import Optional
from datetime import datetime, timedelta, timezone
import httpx
from urllib.parse import urlencode
from ..config import settings


AUTH_BASE = "https://www.linkedin.com/oauth/v2/authorization"
TOKEN_URL = "https://www.linkedin.com/oauth/v2/accessToken"
ME_URL = "https://api.linkedin.com/v2/me"
UGC_POST_URL = "https://api.linkedin.com/v2/ugcPosts"


def build_auth_url(state: str) -> str:
    params = {
        "response_type": "code",
        "client_id": settings.linkedin_client_id,
        "redirect_uri": settings.linkedin_redirect_uri,
        "scope": "r_liteprofile r_emailaddress w_member_social",
        "state": state,
    }
    return f"{AUTH_BASE}?{urlencode(params)}"


def exchange_code_for_token(code: str) -> tuple[str, Optional[str], Optional[datetime]]:
    data = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": settings.linkedin_redirect_uri,
        "client_id": settings.linkedin_client_id,
        "client_secret": settings.linkedin_client_secret,
    }
    with httpx.Client(timeout=10.0) as client:
        resp = client.post(TOKEN_URL, data=data, headers={"Content-Type": "application/x-www-form-urlencoded"})
        resp.raise_for_status()
        payload = resp.json()
        access_token: str = payload["access_token"]
        expires_in: int = payload.get("expires_in", 0)
        expires_at = datetime.now(timezone.utc) + timedelta(seconds=expires_in)
        refresh_token = payload.get("refresh_token")
        return access_token, refresh_token, expires_at


def get_member_urn(access_token: str) -> str:
    headers = {"Authorization": f"Bearer {access_token}"}
    with httpx.Client(timeout=10.0) as client:
        resp = client.get(ME_URL, headers=headers)
        resp.raise_for_status()
        data = resp.json()
        return data.get("id") and f"urn:li:person:{data['id']}"


def post_text_update(access_token: str, author_urn: str, text: str) -> str:
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0",
    }
    body = {
        "author": author_urn,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": text},
                "shareMediaCategory": "NONE",
            }
        },
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"},
    }
    with httpx.Client(timeout=15.0) as client:
        resp = client.post(UGC_POST_URL, headers=headers, json=body)
        resp.raise_for_status()
        return resp.headers.get("x-restli-id", "")
