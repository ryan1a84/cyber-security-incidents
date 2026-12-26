# [사고 기록] CSG Forte (결제·청구 대행, 미국)

> 한 줄 요약: 지자체 세금·공공요금·임대료·DISH 온라인 결제 1주 넘게 차질. AI를 쓴 것으로 보이는 공격에 시스템 차단, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-CSG-FORTE |
| 대상 | CSG Forte (결제·청구 대행, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.17 |
| 유형 | 서비스 중단 |
| 피해 | 지자체 세금·공공요금·임대료·DISH 온라인 결제 1주 넘게 차질 |
| 원인 | AI를 쓴 것으로 보이는 공격에 시스템 차단, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 가용성 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12월 17일쯤부터 CSG Forte 결제 플랫폼이 멈춰 카드 결제, 계좌이체, 온라인 납부가 되지 않았습니다. CSG는 사이버 공격에 대응해 시스템을 내렸고 FBI와 조사하고 있습니다. [보도]
- 뉴욕 롱아일랜드 여러 타운의 재산세, DC Water의 고지서 발송, 임대 관리 업체 Buildium·Rentvine, 위성방송 DISH가 영향을 받았습니다. 그린즈버러시는 수도요금 연체료와 단수를 미뤘습니다. [보도]
- 12월 25일 기준 고객별로 차례로 복구하고 있습니다. 고객 데이터 유출 여부는 밝히지 않았습니다. [공식]

## 2. 공격 기법

- CSG는 AI를 쓴 정교한 공격으로 본다고 밝혔지만 근거나 AI의 역할은 공개하지 않았습니다. [보도] ([Newsweek, CSG Forte cyberattack report (2026.12)](https://newsweek.com/csg-forte-cyberattack-christmas-12868184))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Newsweek, CSG Forte cyberattack report (2026.12)](https://newsweek.com/csg-forte-cyberattack-christmas-12868184))
- 찾아본 곳: CSG 공지, Newsweek, Government Technology.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** Forte를 연동한 기관은 API 키와 가맹점 자격증명을 교체하고 정산 내역의 이상 거래를 대조합니다.
- **결제 대행 이중화:** 세금과 공공요금처럼 기한이 있는 납부는 두 번째 결제 대행사나 현장 수납으로 바로 바꿀 수 있게 준비합니다.
- **연체 처리 기준:** 장애 때 연체료와 서비스 중단을 자동으로 멈추는 기준을 미리 정합니다.

## 참고 자료

- CSG, CSG Service Update (2026.12.25): https://www.csgi.com/csg-service-update
- Newsweek, CSG Forte cyberattack report (2026.12.24): https://newsweek.com/csg-forte-cyberattack-christmas-12868184
- Government Technology, Cyber Attack Disrupts Water Bills in Greensboro, N.C. (2026.12.22): https://www.govtech.com/security/cyber-attack-disrupts-water-bills-in-greensboro-n-c

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
