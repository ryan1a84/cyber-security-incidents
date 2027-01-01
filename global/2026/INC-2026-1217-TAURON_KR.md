# [사고 기록] Tauron (전력·난방, 폴란드)

> 한 줄 요약: 상당수 고객 정보 유출 가능성(규모 미공개). 고객 기록 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-TAURON |
| 대상 | Tauron (전력·난방, 폴란드) |
| 구분 | 해외 |
| 발생일 | 12.17 |
| 공개일 | 12.17 |
| 유형 | 정보 유출 |
| 피해 | 상당수 고객 정보 유출 가능성(규모 미공개) |
| 원인 | 고객 기록 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12.17 Tauron 고객 기록 상당수에 무단 접근이 있었습니다. [보도]
- 웹사이트와 앱의 결제 기능을 일시 중단했고, 정부는 전력 공급에는 위협이 없다고 밝혔습니다. [보도]
- 같은 날 Orlen도 공격받았지만 두 사건이 연결됐다는 증거는 없습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Dark Reading, Hackers Hit 2 Polish Energy Companies, Cause Disruption (2026.12)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption))
- 찾아본 곳: Dark Reading.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 고객 DB 대량 조회·내려받기 임계치 경보와 외부 접속 계정·세션 재발급을 먼저 적용합니다.
- **사칭 피싱 안내:** 이름·연락처가 나간 고객에게 어떤 항목이 유출됐는지와 의심 연락 신고 창구를 함께 알립니다.
- **업무망·운영망 분리:** 결제·물류·생산 시스템을 사무 IT와 나눠, 사무 시스템을 꺼도 핵심 업무가 돌아가게 합니다.

## 참고 자료

- Dark Reading, Hackers Hit 2 Polish Energy Companies, Cause Disruption (2026.12.18): https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
