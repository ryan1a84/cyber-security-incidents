# [사고 기록] Rolex (시계, 고객·딜러 정보, 스위스)

> 한 줄 요약: 여러 나라 고객 정보, 홍콩 약 15만 7천 명(신분증·여권 포함). 애플리케이션이 돌던 Azure 클라우드 무단 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1219-ROLEX |
| 대상 | Rolex (시계, 고객·딜러 정보, 스위스) |
| 구분 | 해외 |
| 발생일 | 12월 초 탐지 |
| 공개일 | 12.19 |
| 유형 | 정보 유출 |
| 피해 | 여러 나라 고객 정보, 홍콩 약 15만 7천 명(신분증·여권 포함) |
| 원인 | 애플리케이션이 돌던 Azure 클라우드 무단 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 스위스 시계 업체 Rolex가 12월 초 시스템 무단 접근을 발견했고 12.18~19 여러 나라 고객에게 알렸습니다. [보도]
- 홍콩 개인정보 감독기관은 홍콩에서만 약 15만 7,050명이 영향받았을 수 있다고 발표했습니다. 홍콩 신분증·여권번호, 금융 정보, 생년월일, 직업 정보가 포함됩니다. [보도]
- 유출된 인증정보와 디지털 키를 교체했고 악용 정황은 없다고 밝혔습니다. 전체 피해 규모는 공개하지 않았습니다. [보도]

## 2. 공격 기법

- 외부인이 Rolex 애플리케이션을 운영하는 Microsoft Azure 클라우드에 접근했습니다. [보도] ([The Nation Thailand, Data breach at Rolex Hong Kong may affect 157,050 people (2026.12)](https://www.nationthailand.com/news/world/40075013))
- 회사가 유출된 인증정보와 키를 교체한 점으로 보아 계정이나 키가 쓰인 것으로 보입니다. [추정] ([The Nation Thailand, Data breach at Rolex Hong Kong may affect 157,050 people (2026.12)](https://www.nationthailand.com/news/world/40075013))
- 찾아본 곳: The Nation, Le Temps, BornCity.

## 3. 재발 방지 점검 포인트

- **클라우드 키 관리:** 클라우드 서비스 계정 키에 만료일을 두고, 평소와 다른 위치에서 쓰이면 자동으로 막습니다. (추정 경로 기준)
- **신분증 정보 보관 기준:** 신분증 번호·사본은 확인이 끝나면 지우고, 꼭 필요하면 다른 고객 정보와 따로 암호화해 둡니다.
- **오래된 데이터 삭제:** 탈퇴·계약 종료 고객 자료는 보유 기한을 정해 자동으로 지웁니다.

## 참고 자료

- The Nation Thailand, Data breach at Rolex Hong Kong may affect 157,050 people (2026.12.24): https://www.nationthailand.com/news/world/40075013
- Le Temps, Rolex, the latest victim of an unprecedented wave of data theft sweeping Switzerland (2026.12.19): https://www.letemps.ch/en/articles/rolex-the-latest-victim-of-an-unprecedented-wave-of-data-theft-sweeping-switzerland

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
