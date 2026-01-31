import socket
import ssl
from datetime import datetime, timezone

from app.core.config import settings


class SSLCheckError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class SSLHostResolutionError(SSLCheckError):
    pass


class SSLConnectionError(SSLCheckError):
    pass


class SSLHandshakeError(SSLCheckError):
    pass


def get_cert_expiry(host: str, port: int | None = None):
    port = port or settings.SSL_DEFAULT_PORT
    ctx = ssl.create_default_context()
    try:
        with socket.create_connection((host, port), timeout=settings.SSL_TIMEOUT_SECONDS) as sock:
            with ctx.wrap_socket(sock, server_hostname=host) as ssock:
                cert = ssock.getpeercert()
                not_after = cert["notAfter"]
                expires_at = datetime.strptime(
                    not_after, "%b %d %H:%M:%S %Y %Z"
                ).replace(tzinfo=timezone.utc)
                return expires_at, cert
    except socket.gaierror as exc:
        raise SSLHostResolutionError("Host not found") from exc
    except (TimeoutError, socket.timeout) as exc:
        raise SSLConnectionError("Connection timed out") from exc
    except ConnectionRefusedError as exc:
        raise SSLConnectionError("Connection refused") from exc
    except ssl.SSLError as exc:
        raise SSLHandshakeError("TLS handshake failed") from exc


def extract_cert_subject(cert: dict) -> str:
    subject_parts = []
    for entry in cert.get("subject", []):
        for key, value in entry:
            subject_parts.append(f"{key}={value}")
    return ", ".join(subject_parts)


def extract_cert_issuer(cert: dict) -> str:
    issuer_parts = []
    for entry in cert.get("issuer", []):
        for key, value in entry:
            issuer_parts.append(f"{key}={value}")
    return ", ".join(issuer_parts)
