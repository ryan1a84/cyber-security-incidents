# [사고 기록] 맨체스터 공항 그룹 MAG (맨체스터·스탠스테드·이스트미들랜즈, 영국)

> 한 줄 요약: 고객 약 870만 명 이메일·전화·차량번호 유출. 외부 공격자 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0827-MAG-AIRPORTS |
| 대상 | 맨체스터 공항 그룹 MAG (맨체스터·스탠스테드·이스트미들랜즈, 영국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 8.27 |
| 유형 | 정보 유출 |
| 피해 | 고객 약 870만 명 이메일·전화·차량번호 유출 |
| 원인 | 외부 공격자 침해, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 영국 맨체스터 공항 그룹이 '권한 없는 제3자'의 침해로 고객 약 870만 명 정보가 접근됐다고 밝혔습니다 [공식]. 공격자는 몸값을 요구했지만 회사는 내지 않았습니다 [공식].

## 2. 공격 기법

- 대상은 주차·라운지·패스트트랙 예약과 공항 와이파이 가입 정보이며, 대부분은 와이파이 가입 이메일이라고 했습니다. [공식] ([ITV News, Millions of customers' data accessed after cyber attack on Manchester Airports Group (2026.08)](https://www.itv.com/news/granada/2026-08-27/customers-data-accessed-after-cyber-attack-on-manchester-airports-group))
- 유출 항목은 이메일·전화번호·차량번호·우편번호이고 결제 정보는 보관하지 않아 빠졌으며, 공항 운영은 영향이 없었습니다. [공식] ([ITV News, Millions of customers' data accessed after cyber attack on Manchester Airports Group (2026.08)](https://www.itv.com/news/granada/2026-08-27/customers-data-accessed-after-cyber-attack-on-manchester-airports-group))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: ITV News(MAG 발표 인용).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 와이파이 가입·예약 데이터가 모이는 마케팅·고객 DB와 위탁 업체 접근 권한부터 점검합니다.
- **데이터 줄이기:** 와이파이 가입 정보 보관 기간을 정해 오래된 기록을 지웁니다.

## 참고 자료

- ITV News, Millions of customers' data accessed after cyber attack on Manchester Airports Group (2026.08.27): https://www.itv.com/news/granada/2026-08-27/customers-data-accessed-after-cyber-attack-on-manchester-airports-group

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
