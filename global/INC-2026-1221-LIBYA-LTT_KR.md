# [사고 기록] 리비아 국영 통신사 LTT (정부 웹사이트 호스팅, 리비아)

> 한 줄 요약: 정부 웹사이트 여러 곳 접속 장애, 자료 유출 여부 미공개. LTT 서버 사이버공격, 방법 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-LIBYA-LTT |
| 대상 | 리비아 국영 통신사 LTT (정부 웹사이트 호스팅, 리비아) |
| 구분 | 해외 |
| 발생일 | 12.20~12.21 |
| 공개일 | 12.21 |
| 유형 | 서비스 중단 |
| 피해 | 정부 웹사이트 여러 곳 접속 장애, 자료 유출 여부 미공개 |
| 원인 | LTT 서버 사이버공격, 방법 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12.21: 리비아 당국이 주말 사이 LTT 서버가 공격받아 정부 웹사이트 접속이 막혔다고 밝혔습니다. LTT는 인터넷·호스팅을 맡은 국영 회사입니다. [보도]
- 어느 기관인지, 정부 자료가 침해됐는지는 밝히지 않았습니다. 국가 대응팀(LY-CERT)이 복구하고 있습니다. [보도]

## 2. 공격 기법

- 침투 방법·공격 주체는 미공개입니다. [보도] ([The Record, Hackers target Libyan state-owned telecom provider, disrupting government services (2026.12.21)](https://therecord.media/libya-telecommunications-ltt-cyberattack-websites-disrupted))
- 찾아본 곳: The Record.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 정부 사이트를 한 호스팅에 모았다면 다른 곳에 정적 안내 페이지를 준비합니다.
- **기관별 분리:** 한 고객 서버의 침해가 다른 기관으로 번지지 않게 관리망과 계정을 나눕니다.

## 참고 자료

- The Record, Hackers target Libyan state-owned telecom provider, disrupting government services (2026.12.21): https://therecord.media/libya-telecommunications-ltt-cyberattack-websites-disrupted

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
