# [사고 기록] 렉싱턴·파이엣 통합정부 (켄터키주, 미국)

> 한 줄 요약: 일부 전산 시스템·이메일 중단, 경찰·911 정상. 네트워크 장애 조사 중, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-LEXINGTON-KY |
| 대상 | 렉싱턴·파이엣 통합정부 (켄터키주, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.17 |
| 유형 | 서비스 중단 |
| 피해 | 일부 전산 시스템·이메일 중단, 경찰·911 정상 |
| 원인 | 네트워크 장애 조사 중, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 켄터키주 렉싱턴 시·카운티 통합정부는 일부 전산 시스템에 장애가 생겨 예방 차원에서 시스템을 내리고 조사하고 있다고 12월 17일 밝혔습니다. [보도]
- 경찰·소방·911은 정상 대응했습니다. 같은 주 초 공공안전 부서의 이메일 송수신에도 문제가 있었습니다. [보도]
- 신원을 밝히지 않은 행위자가 정부 데이터를 가져갔다고 주장했으며, 시는 아직 사실 여부를 확인하지 못했습니다. [주장]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([LEX 18(WLEX), Lexington government investigating network disruption, possible data theft (2026.12)](https://www.lex18.com/news/covering-kentucky/lexington-government-investigating-network-disruption-possible-data-theft))
- 찾아본 곳: LEX 18(WLEX).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 데이터 탈취 주장이 나오면 외부 전송 로그를 먼저 확보해 사실 여부를 빨리 가립니다.
- **공공안전망 분리:** 경찰·소방 이메일과 출동 시스템은 일반 행정망과 나눕니다.

## 참고 자료

- LEX 18(WLEX), Lexington government investigating network disruption, possible data theft (2026.12.17): https://www.lex18.com/news/covering-kentucky/lexington-government-investigating-network-disruption-possible-data-theft

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
