from pydantic import BaseModel


class SSLCheckResponse(BaseModel):
    host: str
    port: int
    expires_at_utc: str
    days_left: int
    issuer: str
    subject: str
