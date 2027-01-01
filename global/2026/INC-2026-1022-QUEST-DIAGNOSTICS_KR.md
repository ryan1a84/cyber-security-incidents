# [사고 기록] Quest Diagnostics (임상검사, 미국)

> 한 줄 요약: 약 245만 명, SSN·진단 코드·검사 결과 포함 가능. Quanum LSM 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1022-QUEST-DIAGNOSTICS |
| 대상 | Quest Diagnostics (임상검사, 미국) |
| 구분 | 해외 |
| 발생일 | 10.21 |
| 공개일 | 10.22 |
| 유형 | 정보 유출 |
| 피해 | 약 245만 명, SSN·진단 코드·검사 결과 포함 가능 |
| 원인 | Quanum LSM 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- Quest Diagnostics가 10월 21일 Quanum LSM 시스템 무단 접근을 알고 8-K(Item 8.01)로 공시했습니다 [공식].
- Quanum LSM은 고객 기관이 검사를 주문하고 결과를 조회하는 시스템이며, 외부인이 환자 기록 일부에 접근한 것으로 봅니다 [공식].
- 전체 범위는 조사 중이고 사업 운영엔 큰 차질이 없다고 했습니다 [공식].
- 후속(12.21): 피해 인원은 약 245만 명으로 확인됐습니다. 10.12~10.21 접근한 자료에는 사회보장번호·진단 코드·검사 결과가 들어 있을 수 있습니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 공시는 '무단 접근'이라고만 적었고 침투 방법, 협력사 연관 여부는 밝히지 않았습니다. [공식] ([Quest Diagnostics, Form 8-K Item 8.01 (SEC, 2026.10.22)](https://www.sec.gov/Archives/edgar/data/0001022079/000094787126000941/ss6979200_8k.htm))
- 찾아본 곳: Quest Diagnostics SEC 8-K 공시.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 기관이 쓰는 검사 주문·결과 포털의 계정 MFA와 기관별 조회 범위 제한부터 점검합니다.
- **대량 조회:** 한 기관 계정이 평소보다 많은 환자 결과를 조회하면 차단·경보합니다.

## 참고 자료

- Quest Diagnostics, Form 8-K Item 8.01 (SEC, 2026.10.22): https://www.sec.gov/Archives/edgar/data/0001022079/000094787126000941/ss6979200_8k.htm
- SecurityWeek, Quest Diagnostics Data Breach Impacts 2.45 Million People (2026.12.21): https://www.securityweek.com/quest-diagnostics-data-breach-impacts-2-45-million-people/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
