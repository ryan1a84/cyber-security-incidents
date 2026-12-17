# [사고 기록] 네덜란드 재무부 (네덜란드)

> 한 줄 요약: 재무부 정책 부서 시스템 무단 접근, 일부 직원 업무 차질. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0323-NL-MINFIN |
| 대상 | 네덜란드 재무부 (네덜란드) |
| 구분 | 해외 |
| 발생일 | 3.19 |
| 공개일 | 3.23 |
| 유형 | 침해 |
| 피해 | 정책 부서 시스템 침해, 일부 직원 업무 차질 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 네덜란드 재무부가 3월 23일 정책 부서 주요 업무를 지원하는 시스템에 무단 접근이 있었다고 확인했습니다 [공식].
- 3월 19일 제3자 통보로 알아챘고, 23일까지 접근을 막았습니다. 국세·관세·수당 시스템은 영향이 없었습니다 [공식].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. 피해 직원 수와 데이터 반출 여부도 밝히지 않았습니다. [보도] ([BleepingComputer, Dutch Ministry of Finance discloses breach affecting employees (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-ministry-of-finance-discloses-breach-affecting-employees/))
- 찾아본 곳: 재무부 발표를 다룬 BleepingComputer 보도. 범행을 주장한 조직은 없었습니다. [보도] ([BleepingComputer, Dutch Ministry of Finance discloses breach affecting employees (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-ministry-of-finance-discloses-breach-affecting-employees/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 통보로 알아챈 사례로, 정부 내부 업무 시스템의 외부 접속 경로와 관리자 계정 로그를 먼저 점검합니다.
- **탐지:** 외부 통보 전에 이상 접근을 잡도록 업무 시스템 로그를 관제에 연결합니다.

## 참고 자료

- BleepingComputer, Dutch Ministry of Finance discloses breach affecting employees (2026.3.24): https://www.bleepingcomputer.com/news/security/dutch-ministry-of-finance-discloses-breach-affecting-employees/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
