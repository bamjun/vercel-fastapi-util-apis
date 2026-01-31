# plan.md

## 목표

- 기능을 계속 추가할 수 있도록 FastAPI 구조를 정리한다.
- 인증(OTP/IP)과 공통 설정을 분리해서 재사용 가능하게 만든다.
- 추후 유틸 기능(도메인/SSL/HTTP/상태 체크 등)을 모듈로 확장한다.

## 현재 구조

```
util-apis/
  app/
    api/
      routes/
        health.py
        ssl.py
      router.py
    core/
      config.py
      security.py
    schemas/
      ssl.py
    services/
      ssl_checker.py
    main.py
  main.py
  README.md
  pyproject.toml
```

## 동작 흐름

1. `app/main.py`에서 FastAPI 앱 생성
2. `app/api/router.py`에서 라우터 등록
3. 각 route에서 인증/검증 로직을 `core/security.py`로 분리해서 호출
4. 비즈니스 로직은 `services/`에 유지
5. 응답 스키마는 `schemas/`에서 관리

## 다음 단계 (확장 우선순위)

1. SSL 체크 고도화
   - SAN(SubjectAltName) 파싱
   - 만료 임박 기준 알림 임계값 파라미터화
   - TLS 버전/암호 스위트 정보 반환
2. HTTP 상태 체크 기능 추가
   - `/check-http` (status code, latency, redirect chain)
3. DNS 조회 유틸
   - A/AAAA/CNAME/TXT 레코드 조회
4. 인증 강화 옵션
   - TOTP + IP allowlist 조합 기본화
   - API key 또는 JWT 추가
5. 관측성
   - 요청 로깅 미들웨어
   - 간단한 metrics 엔드포인트

## 작업 가이드

- 신규 기능은 반드시 `services/`에 핵심 로직을 두고 `routes/`는 얇게 유지
- 공통 설정은 `core/config.py`에만 추가
- 외부 의존성 추가 시 `pyproject.toml`에 명시
- 응답 형식은 `schemas/`에 정의

## 검증

- `/health` OK 확인
- `/check-ssl?host=example.com` 정상 응답
- `REQUIRE_TOTP=true` + 올바른 OTP일 때만 통과
