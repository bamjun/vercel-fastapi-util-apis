from fastapi import HTTPException, Request
import pyotp

from app.core.config import settings


def _get_totp():
    if not settings.TOTP_SECRET:
        return None
    return pyotp.TOTP(settings.TOTP_SECRET)


def verify_totp(code: str | None) -> None:
    if not settings.REQUIRE_TOTP:
        return

    totp = _get_totp()
    if totp is None:
        raise HTTPException(status_code=500, detail="TOTP is required but secret is missing")

    if not code or not totp.verify(code, valid_window=1):
        raise HTTPException(status_code=401, detail="Invalid OTP")


def verify_ip(request: Request) -> None:
    if not settings.ALLOWED_IPS:
        return

    client_ip = request.client.host if request.client else ""
    if client_ip not in settings.ALLOWED_IPS:
        raise HTTPException(status_code=403, detail="IP not allowed")
