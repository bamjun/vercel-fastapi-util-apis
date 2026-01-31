import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")

def _get_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}

class Settings:
    PROJECT_NAME = os.getenv("PROJECT_NAME", "util-apis")
    VERSION = os.getenv("VERSION", "0.1.0")
    TOTP_SECRET = os.getenv("TOTP_SECRET", "")
    REQUIRE_TOTP = _get_bool(os.getenv("REQUIRE_TOTP"), default=False)
    ALLOWED_IPS = [ip.strip() for ip in os.getenv("ALLOWED_IPS", "").split(",") if ip.strip()]
    SSL_DEFAULT_PORT = int(os.getenv("SSL_DEFAULT_PORT", "443"))
    SSL_TIMEOUT_SECONDS = int(os.getenv("SSL_TIMEOUT_SECONDS", "5"))


settings = Settings()
