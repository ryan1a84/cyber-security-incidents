# [사고 기록] Telus Digital (캐나다)

> 한 줄 요약: BPO 업체 일부 시스템 침해 확인. ShinyHunters가 1PB 반출·고객사 28곳 피해와 6,500만 달러 요구를 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0312-TELUS-DIGITAL |
| 대상 | Telus Digital (캐나다) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.12 |
| 유형 | 정보 유출 |
| 피해 | 일부 시스템 침해 확인, BPO 고객사 데이터 대량 반출 주장 |
| 원인 | 이전 유출 자료 속 GCP 자격증명 재사용(주장) |
| 피해 규모 | 중간 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 캐나다 고객센터 위탁(BPO) 업체 Telus Digital이 3월 12일 "일부 시스템에 대한 무단 접근"을 확인했습니다 [공식].
- ShinyHunters는 여러 달에 걸쳐 1PB 가까이 빼냈고 고객사 28곳 자료가 들어 있다며 6,500만 달러를 요구했다고 주장했습니다 [주장].
- 회사는 무엇이 유출됐는지 밝히지 않았습니다. 피해 규모는 공격자 주장이라 한 단계 낮춰 '중간'으로 적었습니다 [추정]. 같은 달 Crunchyroll은 이 회사 상담원 계정을 거쳐 뚫렸다는 주장이 나왔습니다 [주장].

## 2. 공격 기법

- 회사는 일부 시스템 무단 접근을 확인하고 포렌식 업체·수사기관과 조사 중이며 업무는 정상이라고 밝혔습니다. [공식] ([BleepingComputer, Telus Digital confirms breach after hacker claims 1 petabyte data theft (2026.3)](https://www.bleepingcomputer.com/news/security/telus-digital-confirms-breach-after-hacker-claims-1-petabyte-data-theft/))
- 공격자는 Salesloft Drift 사고(2025) 유출 자료에서 찾은 Google Cloud Platform 자격증명으로 처음 들어왔다고 주장했습니다. [주장] ([BleepingComputer, Telus Digital confirms breach after hacker claims 1 petabyte data theft (2026.3)](https://www.bleepingcomputer.com/news/security/telus-digital-confirms-breach-after-hacker-claims-1-petabyte-data-theft/))
- 이어 TruffleHog로 반출 자료를 훑어 다른 자격증명을 찾고 대형 BigQuery 인스턴스까지 접근했다고 주장했습니다. [주장] ([BleepingComputer, Telus Digital confirms breach after hacker claims 1 petabyte data theft (2026.3)](https://www.bleepingcomputer.com/news/security/telus-digital-confirms-breach-after-hacker-claims-1-petabyte-data-theft/))
- 반출 주장 자료엔 상담 기록·통화 녹음, 상담원 평가, 소스 코드, FBI 신원조사 결과, Salesforce 데이터가 포함됩니다. [주장] ([BleepingComputer, Telus Digital confirms breach after hacker claims 1 petabyte data theft (2026.3)](https://www.bleepingcomputer.com/news/security/telus-digital-confirms-breach-after-hacker-claims-1-petabyte-data-theft/))

## 3. 재발 방지 점검 포인트

- **유출 자격증명 교체:** 협력 SaaS 사고 뒤엔 그 SaaS에 남았던 클라우드 키·토큰을 전부 찾아 폐기하고 교체합니다 (추정 경로 기준).
- **비밀값 노출:** 저장소·티켓·공유 문서에 박힌 키를 정기적으로 스캔해 공격자보다 먼저 찾아냅니다.
- **고객사 데이터 분리:** BPO처럼 여러 고객사 데이터를 다루는 환경은 고객사별로 계정·저장소를 나눠 한 번의 침해가 번지지 않게 합니다.

## 참고 자료

- BleepingComputer, Telus Digital confirms breach after hacker claims 1 petabyte data theft (2026.3.12): https://www.bleepingcomputer.com/news/security/telus-digital-confirms-breach-after-hacker-claims-1-petabyte-data-theft/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
