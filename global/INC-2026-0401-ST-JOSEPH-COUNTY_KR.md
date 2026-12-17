# [사고 기록] 세인트조지프 카운티 (인디애나주, 미국)

> 한 줄 요약: 외부 업체 팩스 서버를 거친 침해 확인. 이란 연계 그룹이 2TB 탈취 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0401-ST-JOSEPH-COUNTY |
| 대상 | 세인트조지프 카운티 (인디애나주, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.1 |
| 유형 | 정보 유출 |
| 피해 | 카운티 자료 2TB 탈취 주장, 침해 사실 확인 |
| 원인 | 외부 업체 팩스 서버를 거친 침해, 이란 연계 Handala 주장 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 (추정) |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 이란 정부 연계로 알려진 Handala가 인디애나주 세인트조지프 카운티 자료 약 2TB를 빼냈다고 주장했습니다 [주장]. 카운티는 침해 사실을 인정하면서 외부 업체가 운영하는 팩스 서버와 관련이 있다고 밝혔습니다 [보도].

## 2. 공격 기법

- 4월 1일 Handala가 카운티 데이터 침해를 주장했고, 같은 날 지역 언론이 보도했습니다. [보도] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))
- 카운티는 침해가 제3자 업체의 팩스 서버와 연결돼 있다고 설명했습니다. [보도] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))
- 팩스 서버가 어떻게 뚫렸는지, 실제 빠져나간 자료 범위는 공개되지 않았습니다. [보도] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))

## 3. 재발 방지 점검 포인트

- **외부 업체 장비:** 팩스·출력 서버처럼 위탁 운영 장비를 자산 목록에 넣고, 내부망과 분리합니다. (추정 경로 기준)
- **위탁사 접근:** 업체 계정·원격 접속 경로를 정기 점검하고, 대량 반출을 탐지합니다. (추정 경로 기준)

## 참고 자료

- BlackFog, The State of Ransomware: April 2026 (2026.4 정리): https://blackfog.com/the-state-of-ransomware-april-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
