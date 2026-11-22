import hmac
import os
from typing import Optional
from dotenv import load_dotenv
from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models import DBUser
from schemas import RevenueCatEvent, RevenueCatWebhookPayload

load_dotenv()

router = APIRouter(
    prefix="/webhooks",
    tags=["Webhooks"],
)

PRO_GRANT_EVENTS = frozenset({
    "INITIAL_PURCHASE",
    "RENEWAL",
    "UNCANCELLATION",
    "NON_RENEWING_PURCHASE",
})

PRO_REVOKE_EVENTS = frozenset({
    "EXPIRATION",
})


def _verify_webhook_authorization(authorization: Optional[str]) -> None:
    """Validate the RevenueCat Authorization header against REVENUECAT_WEBHOOK_SECRET."""
    expected_secret = os.getenv("REVENUECAT_WEBHOOK_SECRET", "").strip()
    if not expected_secret or not authorization or not authorization.strip():
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized webhook request.",
        )

    provided = authorization.strip()
    direct_match = hmac.compare_digest(provided, expected_secret)

    # Also support `Bearer <secret>` when REVENUECAT_WEBHOOK_SECRET stores the bare secret.
    bearer_match = False
    if not expected_secret.lower().startswith("bearer "):
        bearer_match = hmac.compare_digest(provided, f"Bearer {expected_secret}")

    if not (direct_match or bearer_match):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized webhook request.",
        )


def _extract_numeric_user_id(event: RevenueCatEvent) -> Optional[int]:
    """Resolve DBUser.id from RevenueCat app_user_id (with original/aliases fallback)."""
    candidates: list[str] = []
    if event.app_user_id:
        candidates.append(event.app_user_id)
    if event.original_app_user_id:
        candidates.append(event.original_app_user_id)
    if event.aliases:
        candidates.extend(event.aliases)

    for raw in candidates:
        cleaned = str(raw).strip()
        if cleaned.isdigit():
            return int(cleaned)
    return None


@router.post("/revenuecat", status_code=status.HTTP_200_OK)
def handle_revenuecat_webhook(
    payload: RevenueCatWebhookPayload,
    authorization: Optional[str] = Header(default=None),
    db: Session = Depends(get_db),
):
    _verify_webhook_authorization(authorization)

    event = payload.event
    event_type = event.type.strip().upper()

    if event_type == "TEST":
        return {"status": "ok", "event_type": event_type}

    user_id = _extract_numeric_user_id(event)
    if user_id is None:
        return {
            "status": "ignored",
            "reason": "non_numeric_app_user_id",
            "event_type": event_type,
        }

    user = db.query(DBUser).filter(DBUser.id == user_id).first()
    if not user:
        return {
            "status": "ignored",
            "reason": "user_not_found",
            "event_type": event_type,
            "user_id": user_id,
        }

    if event_type in PRO_GRANT_EVENTS:
        user.is_pro = True
        db.commit()
        db.refresh(user)
        return {
            "status": "ok",
            "event_type": event_type,
            "user_id": user.id,
            "is_pro": True,
        }

    if event_type in PRO_REVOKE_EVENTS:
        user.is_pro = False
        db.commit()
        db.refresh(user)
        return {
            "status": "ok",
            "event_type": event_type,
            "user_id": user.id,
            "is_pro": False,
        }

    # CANCELLATION and other informational events preserve current is_pro state
    # until billing period ends and EXPIRATION is delivered.
    return {
        "status": "ignored",
        "event_type": event_type,
        "user_id": user.id,
        "is_pro": bool(user.is_pro),
    }
