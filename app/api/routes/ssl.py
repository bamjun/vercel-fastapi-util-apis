from datetime import datetime, timezone

from fastapi import APIRouter, Request

from app.core.security import verify_ip, verify_totp
from app.schemas.ssl import SSLCheckResponse
from app.services.ssl_checker import extract_cert_issuer, extract_cert_subject, get_cert_expiry

router = APIRouter()


@router.get("/check-ssl", response_model=SSLCheckResponse)
def check_ssl(host: str, request: Request, port: int | None = None, auth: str | None = None):
    verify_ip(request)
    verify_totp(auth)

    expires_at, cert = get_cert_expiry(host, port)
    days_left = (expires_at - datetime.now(timezone.utc)).days

    return SSLCheckResponse(
        host=host,
        port=port or 443,
        expires_at_utc=expires_at.isoformat(),
        days_left=days_left,
        issuer=extract_cert_issuer(cert),
        subject=extract_cert_subject(cert),
    )
