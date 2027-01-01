# [사고 기록] CDS Superstores (The Range·Wilko·Homebase, 유통, 영국)

> 한 줄 요약: 온라인 고객 이름·연락처·주소, 일부 카드 유효기간. 사내 시스템 일시 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1215-CDS-SUPERSTORES |
| 대상 | CDS Superstores (The Range·Wilko·Homebase, 유통, 영국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.15 |
| 유형 | 정보 유출 |
| 피해 | 온라인 고객 이름·연락처·주소, 일부 카드 유효기간 |
| 원인 | 사내 시스템 일시 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- The Range·Wilko·Homebase를 운영하는 CDS Superstores가 12.15 고객에게 정보 유출을 알렸습니다. [보도]
- 이름·이메일·전화번호·배송지가 대상이고, The Range 고객은 청구지와 카드 소유자 이름·유효기간·일부 가린 카드번호도 포함됩니다. 전체 카드번호와 CVV는 제외됩니다. [보도]
- 시스템을 내리고 접근을 막았으며 감독기관 ICO에 신고했습니다. 인원은 공개하지 않았습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([ITV News, The Range, Wilko and Homebase customer data accessed in cyberattack (2026.12)](https://www.itv.com/news/2026-12-15/the-range-wilko-and-homebase-customer-data-accessed-in-cyberattack))
- 찾아본 곳: ITV News, Hackread.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 고객 DB 대량 조회·내려받기 임계치 경보와 외부 접속 계정·세션 재발급을 먼저 적용합니다.
- **브랜드별 고객 DB 분리:** 여러 브랜드를 한 시스템으로 운영하면 브랜드별로 DB 계정과 권한을 나눠 한 번에 전부 조회되지 않게 합니다.
- **사칭 피싱 안내:** 이름·연락처가 나간 고객에게 어떤 항목이 유출됐는지와 의심 연락 신고 창구를 함께 알립니다.

## 참고 자료

- ITV News, The Range, Wilko and Homebase customer data accessed in cyberattack (2026.12.15): https://www.itv.com/news/2026-12-15/the-range-wilko-and-homebase-customer-data-accessed-in-cyberattack
- Hackread, Top UK Brands The Range, Gumtree, Travelodge and Sainsbury's Disclose Breaches (2026.12.16): https://hackread.com/uk-brands-range-travelodge-gumtree-sainsburys-breaches/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
