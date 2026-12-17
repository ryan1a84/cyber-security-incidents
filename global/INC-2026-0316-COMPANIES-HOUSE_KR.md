# [사고 기록] 영국 기업등록청 Companies House (영국)

> 한 줄 요약: 로그인만 하면 남의 회사 대시보드 열람·수정 가능. 5개월간 노출, 악용 여부 조사 중.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0316-COMPANIES-HOUSE |
| 대상 | 영국 기업등록청 Companies House (영국) |
| 구분 | 해외 |
| 발생일 | 2025.10 |
| 공개일 | 3.16 |
| 유형 | 취약점 노출 |
| 피해 | 약 500만 개 회사 임원 생년월일·주소 열람·변경 가능 |
| 원인 | WebFiling 화면 전환 시 권한 검사 누락 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 영국 기업등록청이 3월 16일 WebFiling 서비스 결함을 확인하고 ICO·NCSC에 신고했습니다 [공식].
- 2025년 10월 시스템 개편 때 생긴 결함으로 약 5개월간, 약 500만 개 회사 정보가 노출된 것으로 알려졌습니다 [보도].
- 실제 악용은 확인되지 않아 규모를 한 단계 낮춰 '중간'으로 적었습니다 [추정].

## 2. 공격 기법

- 로그인한 사용자가 '다른 회사 대신 제출'에서 아무 회사 번호를 넣고 인증 코드 화면에서 '뒤로'를 누르면 그 회사 대시보드로 들어갔습니다. [보도] ([BleepingComputer, UK's Companies House confirms security flaw exposed business data (2026.3)](https://www.bleepingcomputer.com/news/security/uks-companies-house-confirms-security-flaw-exposed-business-data/))
- 비공개인 임원 생년월일·집 주소·회사 이메일이 보였고, 다른 회사의 일부 정보를 무단으로 바꿀 수도 있었습니다. [공식] ([BleepingComputer, UK's Companies House confirms security flaw exposed business data (2026.3)](https://www.bleepingcomputer.com/news/security/uks-companies-house-confirms-security-flaw-exposed-business-data/))
- 외부 제보자가 찾았고, 기관은 3월 13일 서비스를 내리고 16일 고쳐 재개했습니다. [보도] ([BleepingComputer, UK's Companies House confirms security flaw exposed business data (2026.3)](https://www.bleepingcomputer.com/news/security/uks-companies-house-confirms-security-flaw-exposed-business-data/))

## 3. 재발 방지 점검 포인트

- **서버 측 권한 검사:** 화면 흐름(뒤로 가기 등)과 상관없이 모든 요청에서 사용자와 대상 회사의 권한 관계를 서버가 확인합니다.
- **개편 후 점검:** 시스템 개편 뒤엔 권한 우회(IDOR) 시나리오를 넣은 점검을 배포 조건으로 둡니다.
- **제보 창구:** 외부 제보가 늦게 닿지 않도록 취약점 신고 창구와 응답 기한을 공개합니다.

## 참고 자료

- BleepingComputer, UK's Companies House confirms security flaw exposed business data (2026.3.16): https://www.bleepingcomputer.com/news/security/uks-companies-house-confirms-security-flaw-exposed-business-data/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
