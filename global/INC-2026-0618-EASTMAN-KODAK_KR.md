# [사고 기록] 이스트먼 코닥 (Eastman Kodak, 미국)

> 한 줄 요약: 회사 데이터 일부 무단 접근 확인. ShinyHunters가 고객 정보 220만 건 주장, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0618-EASTMAN-KODAK |
| 대상 | 이스트먼 코닥 (Eastman Kodak, 미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.18 |
| 유형 | 정보 유출 |
| 피해 | 회사 데이터 일부 접근, 220만 건 주장 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- ShinyHunters가 코닥 고객 개인정보와 내부 자료 220만 건을 가져갔다며 6월 18일까지 연락하라고 협박했습니다 [주장].
- 코닥은 제한된 양의 회사 데이터에 무단 접근이 있었고 사고는 억제된 것으로 보인다고 확인했습니다 [공식].
- 외부 보안 전문가를 투입하고 수사기관에 신고했습니다 [공식].

## 2. 공격 기법

- 코닥은 BleepingComputer·SecurityWeek에 "제한된 양의 회사 데이터"가 접근됐다고 밝혔지만 항목은 설명하지 않았습니다. [공식] ([Malwarebytes, Kodak confirms breach as ShinyHunters' leak threat reaches deadline (2026.6)](https://www.malwarebytes.com/blog/news/2026/06/kodak-confirms-breach-as-shinyhunters-leak-threat-reaches-deadline))
- ShinyHunters는 "220만 건 넘는 고객 개인정보와 내부 기업 데이터"를 주장했지만 증거는 공개하지 않았습니다. [주장] ([Malwarebytes, Kodak confirms breach as ShinyHunters' leak threat reaches deadline (2026.6)](https://www.malwarebytes.com/blog/news/2026/06/kodak-confirms-breach-as-shinyhunters-leak-threat-reaches-deadline))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Malwarebytes(BleepingComputer·SecurityWeek 인용), cm-alliance 6월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** ShinyHunters가 자주 쓰는 헬프데스크 사칭 전화(vishing)와 SaaS 연동 앱 승인 경로부터 점검합니다.
- **SaaS 대량 조회:** CRM·고객 DB의 API 대량 조회와 낯선 연동 앱 토큰 발급을 경보로 겁니다.

## 참고 자료

- Malwarebytes, Kodak confirms breach as ShinyHunters' leak threat reaches deadline (2026.6.18): https://www.malwarebytes.com/blog/news/2026/06/kodak-confirms-breach-as-shinyhunters-leak-threat-reaches-deadline

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
