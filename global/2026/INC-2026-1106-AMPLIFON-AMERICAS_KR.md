# [사고 기록] Amplifon Americas (미국)

> 한 줄 요약: 약 133만 명(의료·신분증·일부 SSN). 내부 시스템 침입 후 파일 반출, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1106-AMPLIFON-AMERICAS |
| 대상 | Amplifon Americas (미국) |
| 구분 | 해외 |
| 발생일 | 1.18~2.8 (파일 반출) |
| 공개일 | 11.6 |
| 유형 | 정보 유출 |
| 피해 | 약 133만 명(의료·신분증·일부 SSN) |
| 원인 | 내부 시스템 침입 후 파일 반출, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 보청기 업체 Amplifon Americas가 1~2월 침입으로 133만여 명 정보가 빠져나갔다고 공지했습니다 [공식]. 텍사스 신고는 1,332,826명입니다 [보도].
- 유출 항목엔 운전면허 등 신분증 번호, 청력·의료 정보, 보험 정보, 일부 SSN·금융 정보가 있습니다 [공식].

## 2. 공격 기법

- 1월 내부 시스템에 침입한 공격자가 1월 18일~2월 8일 일부 시스템의 파일을 복사했습니다. [공식] ([SecurityWeek, Amplifon Americas Data Breach Impacts 1.3 Million (2026.11)](https://www.securityweek.com/amplifon-americas-data-breach-impacts-1-3-million/))
- 침입은 빠르게 막았지만 유출 파일 검토에 약 8개월이 걸렸습니다. [보도] ([SecurityWeek, Amplifon Americas Data Breach Impacts 1.3 Million (2026.11)](https://www.securityweek.com/amplifon-americas-data-breach-impacts-1-3-million/))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: SecurityWeek, 보안 매체 검색. [보도] ([SecurityWeek, Amplifon Americas Data Breach Impacts 1.3 Million (2026.11)](https://www.securityweek.com/amplifon-americas-data-breach-impacts-1-3-million/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 의료·신분증 정보가 있는 파일 서버의 외부 접근 경로와 계정을 점검합니다.
- **반출 탐지:** 3주에 걸친 파일 복사를 잡도록 파일 서버 대량 접근 알림을 둡니다.
- **통지 지연:** 유출 데이터 검토를 외부 전문가와 병행해 통지까지 시간을 줄입니다.

## 참고 자료

- SecurityWeek, Amplifon Americas Data Breach Impacts 1.3 Million (2026.11.9): https://www.securityweek.com/amplifon-americas-data-breach-impacts-1-3-million/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
