# [사고 기록] Aura (미국)

> 한 줄 요약: 신원 보호 업체에서 연락처 약 90만 건 유출. 직원 보이스피싱으로 마케팅 도구 계정이 뚫림.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0318-AURA |
| 대상 | Aura (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.18 |
| 유형 | 정보 유출 |
| 피해 | 마케팅 연락처 약 90만 건(고객 약 3.5만 명 포함) |
| 원인 | 직원 대상 보이스피싱(vishing)으로 계정 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 신원 보호 서비스 업체 Aura가 3월 18일 무렵 마케팅 연락처 유출을 확인했습니다 [공식].
- 2021년 인수한 회사가 쓰던 마케팅 도구의 자료로, 약 90만 건 가운데 현·전 고객은 약 3만 5천 명입니다 [공식].
- ShinyHunters가 범행을 주장하고 자료를 공개했습니다 [주장].

## 2. 공격 기법

- 회사는 원인을 "직원을 노린 보이스피싱 공격"이라고 밝혔습니다. [공식] ([BleepingComputer, Aura confirms data breach exposing 900,000 marketing contacts (2026.3)](https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/))
- 유출 항목은 이름·이메일·집 주소·전화번호이고, SSN·비밀번호·금융 정보는 포함되지 않았다고 했습니다. [공식] ([BleepingComputer, Aura confirms data breach exposing 900,000 marketing contacts (2026.3)](https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/))
- ShinyHunters가 Okta SSO를 뚫었다는 주장에 대해 회사는 답하지 않았습니다. [주장] ([BleepingComputer, Aura confirms data breach exposing 900,000 marketing contacts (2026.3)](https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/))

## 3. 재발 방지 점검 포인트

- **보이스피싱 계정 탈취:** 헬프데스크·직원 대상 전화 사칭에 대비해 SSO에 피싱 방지 MFA를 걸고 MFA 재등록 절차를 엄격히 합니다.
- **인수 회사 자산:** 인수한 회사의 마케팅 도구·데이터를 목록에 올리고, 쓰지 않는 데이터는 지웁니다.
- **대량 조회:** 마케팅·CRM 도구의 대량 내보내기를 경보로 올립니다.

## 참고 자료

- BleepingComputer, Aura confirms data breach exposing 900,000 marketing contacts (2026.3.18): https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
