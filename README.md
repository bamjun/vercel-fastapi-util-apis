# util-apis

FastAPI 기반의 유틸리티 API 모음입니다. 현재는 SSL 인증서 만료일 체크 기능을 제공합니다.

## Quickstart

```bash
uvicorn main:app --reload
```

- Docs: `http://localhost:8000/docs`
- Health: `GET /health`
- SSL check: `GET /check-ssl?host=example.com&port=443&auth=123456`

## Environment

- `TOTP_SECRET`: TOTP 비밀키 (base32)
- `REQUIRE_TOTP`: `true`면 OTP 필수
- `ALLOWED_IPS`: 허용 IP 목록 (comma-separated)
- `SSL_DEFAULT_PORT`: 기본 포트 (기본 443)
- `SSL_TIMEOUT_SECONDS`: 연결 타임아웃 초 (기본 5)

## Notes

- `REQUIRE_TOTP=true`인데 `TOTP_SECRET`가 없으면 500 에러가 발생합니다.
- Apps Script에서 TOTP를 생성해 붙이는 방식으로 자동 호출이 가능합니다.


## Deploy to vercel

- vercel 배포용 파일
```
api/index.py
vercel.json
```

## create TOTP_SECRET key

```
uv run python -c "import pyotp; print(pyotp.random_base32())"
```