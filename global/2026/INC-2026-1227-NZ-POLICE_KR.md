# [사고 기록] 뉴질랜드 경찰 (외부 업체가 운영하는 정보 시스템, 뉴질랜드)

> 한 줄 요약: 일부 내부 정보 유출 추정, 내용·규모 미공개. 외부 업체 제공 시스템 침입, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1227-NZ-POLICE |
| 대상 | 뉴질랜드 경찰 (외부 업체가 운영하는 정보 시스템, 뉴질랜드) |
| 구분 | 해외 |
| 발생일 | 12.24 |
| 공개일 | 12.27 |
| 유형 | 공급망 |
| 피해 | 일부 내부 정보 유출 추정, 내용·규모 미공개 |
| 원인 | 외부 업체 제공 시스템 침입, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-29 |

## 1. 사건 개요

- 12.24: 업체와 사이버보안센터가 이상 활동을 찾아 시스템을 껐습니다. [보도]
- 경찰은 일찍 막았지만 그사이 일부 정보가 나간 것으로 봅니다. 핵심 시스템은 영향이 없습니다. [보도]
- 현지 매체 RNZ는 상황 정보 시스템 RIOD로 봤습니다. 경찰은 시스템 이름을 밝히지 않았습니다. [보도]

## 2. 공격 기법

- 침투 방법과 업체 이름은 미공개입니다. [보도] ([BreachNews, 뉴질랜드 경찰 업체 운영 시스템 정보 유출 추정 (2026.12.27)](https://breachnews.com/cyber-attacks/new-zealand-police-vendor-intelligence-system-cyberattack/))
- 찾아본 곳: BreachNews, Hacked.com(RNZ 인용), 보안뉴스.

## 3. 재발 방지 점검 포인트

- **외부 업체 시스템:** 업체가 운영하는 업무 시스템은 접속 기록을 기관이 직접 받아 봅니다.

## 참고 자료

- BreachNews, 뉴질랜드 경찰 업체 운영 시스템 정보 유출 추정 (2026.12.27): https://breachnews.com/cyber-attacks/new-zealand-police-vendor-intelligence-system-cyberattack/
- Hacked.com, 뉴질랜드 경찰 성탄 전야 공격 (2026.12.27): https://hacked.com/news/new-zealand-police-christmas-eve-cyberattack/
- 보안뉴스, 뉴질랜드 경찰 협력사 시스템 침해 (2026.12.28): https://www.boannews.com/news/articleView.html?idxno=148265

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
