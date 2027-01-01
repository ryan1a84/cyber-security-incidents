# [사고 기록] 페인츠빌 공공사업위원회 (수도·가스, 켄터키주, 미국)

> 한 줄 요약: 행정 전산·카드 결제 중단, 수도·가스 공급 정상. 일부 시스템 사이버 사고, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1215-PAINTSVILLE-UTILITIES |
| 대상 | 페인츠빌 공공사업위원회 (수도·가스, 켄터키주, 미국) |
| 구분 | 해외 |
| 발생일 | 12.13 탐지 |
| 공개일 | 12.15 |
| 유형 | 서비스 중단 |
| 피해 | 행정 전산·카드 결제 중단, 수도·가스 공급 정상 |
| 원인 | 일부 시스템 사이버 사고, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 켄터키주 페인츠빌의 수도·가스 사업자는 12월 13일 정오께 전산 중단을 발견했고, 12월 15일 긴급회의에서 사이버 사고로 규정하고 조사를 맡을 로펌을 선임하기로 했습니다. [보도]
- 행정 업무와 신용카드 결제가 막혔습니다. 정수·급수, 하수 수거, 가스 공급은 계속됐습니다. 고객 정보 영향은 공개되지 않았습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([The Paintsville Herald, Law firm hired to investigate Paintsville Utilities cybersecurity incident (2026.12)](https://www.paintsvilleherald.com/news/law-firm-hired-to-investigate-paintsville-utilities-cybersecurity-incident/article_673f4458-1029-4030-9c0f-dcbe34f972cc.html))
- 찾아본 곳: The Paintsville Herald.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 행정망과 정수·가스 제어망 사이의 연결을 확인하고 필요 없는 접속을 끊습니다.
- **요금 결제 대체:** 카드 결제가 멈출 때 쓸 외부 결제 창구와 연체 유예 규정을 준비합니다.

## 참고 자료

- The Paintsville Herald, Law firm hired to investigate Paintsville Utilities cybersecurity incident (2026.12.16): https://www.paintsvilleherald.com/news/law-firm-hired-to-investigate-paintsville-utilities-cybersecurity-incident/article_673f4458-1029-4030-9c0f-dcbe34f972cc.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
