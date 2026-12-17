# [사고 기록] DigiCert (미국)

> 한 줄 요약: 고객 연락처, 일부 신원확인 서류(면허·여권 등), 인원 미공개. 서버 이전 때 VPN 안 시스템이 외부 노출, 자가가입·인가 결함.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1105-DIGICERT |
| 대상 | DigiCert (미국) |
| 구분 | 해외 |
| 발생일 | 2025.2 노출, 6.27~7.2 접근 |
| 공개일 | 11.5 |
| 유형 | 정보 유출 |
| 피해 | 고객 연락처, 일부 신원확인 서류(면허·여권 등), 인원 미공개 |
| 원인 | 서버 이전 때 VPN 안 시스템이 외부 노출, 자가가입·인가 결함 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 인증서 발급 기관 DigiCert가 내부 업무 시스템 노출로 고객 정보와 일부 신원확인 서류가 열람됐다고 고객에게 알렸습니다 [공식].
- 고객 로그인 정보와 발급된 인증서는 안전하다고 했습니다 [공식].

## 2. 공격 기법

- 2025년 2월 서버 이전 중 VPN으로만 닿던 내부 업무 시스템이 실수로 인터넷에 노출됐습니다. [공식] ([BleepingComputer, DigiCert data breach exposes customer information, identity documents (2026.11)](https://www.bleepingcomputer.com/news/security/digicert-data-breach-exposes-customer-information-identity-documents/))
- 그 시스템엔 다른 앱용 자가가입 기능이 있어 외부인이 계정을 만들 수 있었고, 인가 결함으로 그 계정이 보관된 고객 기록을 읽을 수 있었습니다. [보도] ([BleepingComputer, DigiCert data breach exposes customer information, identity documents (2026.11)](https://www.bleepingcomputer.com/news/security/digicert-data-breach-exposes-customer-information-identity-documents/))
- 6월 무단 계정을 찾았지만 계정 생성 문제로만 처리했고, 6월 27일~7월 2일 데이터 접근은 10월 19일 재조사에서 확인했습니다. [공식] ([BleepingComputer, DigiCert data breach exposes customer information, identity documents (2026.11)](https://www.bleepingcomputer.com/news/security/digicert-data-breach-exposes-customer-information-identity-documents/))

## 3. 재발 방지 점검 포인트

- **서버 이전:** 이전·재구성 뒤 외부 노출 여부를 보안 검토 체크리스트로 확인합니다.
- **자가가입:** 내부 시스템의 자가가입 기능을 끄고, 새 계정에 고객 데이터 권한이 붙지 않게 합니다.
- **사고 판정:** 무단 계정을 찾으면 계정 문제로 닫지 말고 그 계정의 데이터 접근 기록까지 확인합니다.

## 참고 자료

- BleepingComputer, DigiCert data breach exposes customer information, identity documents (2026.11.5): https://www.bleepingcomputer.com/news/security/digicert-data-breach-exposes-customer-information-identity-documents/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
