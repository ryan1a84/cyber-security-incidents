# [사고 기록] 트레니탈리아 (Trenitalia, 이탈리아)

> 한 줄 요약: 고객 신원·신분증·여행 정보 유출 통지. 2025년 10월 탐지, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0626-TRENITALIA |
| 대상 | 트레니탈리아 (Trenitalia, 이탈리아) |
| 구분 | 해외 |
| 발생일 | 2025.10 |
| 공개일 | 6.26 |
| 유형 | 정보 유출 |
| 피해 | 고객 신분증·생년월일·여행 정보, 규모 미공개 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 이탈리아 국영 철도 운영사 트레니탈리아가 6월 26일 영향받았을 수 있는 고객에게 개인정보 유출을 메일로 알렸습니다 [보도].
- 침해는 2025년 10월 처음 탐지됐다고 보도됐고, 대상 고객을 가려내는 데 8개월 가까이 걸렸습니다 [보도].
- 개인정보보호청(Garante)과 국가 CSIRT에 신고하고 로마 검찰에 고소했습니다 [보도].

## 2. 공격 기법

- 유출 항목은 이름, 생년월일, 주소, 이메일, 전화번호, 여행 정보, 마일리지 카드 번호, 직업 정보, 신분증 정보입니다. 결제 정보와 로그인 계정은 빠졌다고 했습니다. [보도] ([Business Travel News Europe, Trenitalia cyber attack exposes sensitive customer data (2026.6)](https://www.businesstravelnewseurope.com/Ground-Transport/Trenitalia-cyber-attack-exposes-sensitive-customer-data))
- 회사는 "광범위한 기술·보안 분석을 마친 뒤에야 피해 고객을 특정해 통지할 수 있었다"고 설명했습니다. [보도] ([Business Travel News Europe, Trenitalia cyber attack exposes sensitive customer data (2026.6)](https://www.businesstravelnewseurope.com/Ground-Transport/Trenitalia-cyber-attack-exposes-sensitive-customer-data))
- 데이터가 몇 달 동안 다크웹에 있었을 수 있다는 보도가 있습니다. 범행 조직은 밝혀지지 않았습니다. [보도] ([Business Travel News Europe, Trenitalia cyber attack exposes sensitive customer data (2026.6)](https://www.businesstravelnewseurope.com/Ground-Transport/Trenitalia-cyber-attack-exposes-sensitive-customer-data))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Business Travel News Europe, Data Breaches Digest 6월 목록.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 예약·회원 DB에 닿는 외부 경로와 위탁 운영 계정부터 점검합니다.
- **영향 범위 확정:** 탐지에서 통지까지 8개월이 걸렸습니다. 고객 DB 조회 기록을 미리 남겨 두어야 대상자를 빨리 가립니다.

## 참고 자료

- Business Travel News Europe, Trenitalia cyber attack exposes sensitive customer data (2026.6.30): https://www.businesstravelnewseurope.com/Ground-Transport/Trenitalia-cyber-attack-exposes-sensitive-customer-data

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
