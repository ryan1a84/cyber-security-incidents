# [사고 기록] Southern Company (전력, 미국)

> 한 줄 요약: 조지아·앨라배마·미시시피 전력 자회사 고객 약 40만 명 계정 정보 열람. 고객 포털 경유, 방법 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1005-SOUTHERN-COMPANY |
| 대상 | Southern Company (전력, 미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 10.5 |
| 유형 | 정보 유출 |
| 피해 | 고객 포털 계정 약 40만 명 일부 정보 열람 |
| 원인 | 온라인 고객 포털 무단 열람, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 전력회사 Southern Company가 외부인이 온라인 고객 포털에서 계정 정보 일부를 열람했다고 밝혔습니다 [공식].
- 피해 고객은 약 40만 명이며, 그중 약 10만 명이 Alabama Power 고객입니다 [공식].
- 즉시 차단했고 진행 중인 무단 접근은 없다고 했으며, 피해 고객에게 신용 모니터링을 제공합니다 [공식].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 열람된 정보는 '제한된 계정 정보'라고만 밝혔고, 침투 방법은 공개하지 않았습니다. [보도] ([WVTM 13, Southern Company detects unauthorized access to customer accounts (2026.10.5)](https://www.wvtm13.com/article/southern-company-detects-unauthorized-access-to-customer-accounts/74038513))
- 찾아본 곳: 회사 대변인 발언을 인용한 WVTM 13 보도.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 포털에 대한 대량 로그인·조회 시도(크리덴셜 스터핑 등)를 계정·IP 단위로 묶어 탐지합니다.
- **포털 계정:** 고객 포털 로그인에 추가 인증과 비정상 조회량 제한을 둡니다.

## 참고 자료

- WVTM 13, Southern Company detects unauthorized access to customer accounts (2026.10.5): https://www.wvtm13.com/article/southern-company-detects-unauthorized-access-to-customer-accounts/74038513

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
