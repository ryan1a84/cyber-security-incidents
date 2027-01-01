# [사고 기록] Crous (학생복지기관 식당 온라인 판매, 프랑스)

> 한 줄 요약: 이용자 3만 2천 명 이름·이메일·학생번호·주문 내역. 온라인 식당 판매 서비스 무단 접근, 계정 악용 추정.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-CROUS-FOOD-SALES |
| 대상 | Crous (학생복지기관 식당 온라인 판매, 프랑스) |
| 구분 | 해외 |
| 발생일 | 12.22 탐지 |
| 공개일 | 12.23 |
| 유형 | 정보 유출 |
| 피해 | 이용자 3만 2천 명 이름·이메일·학생번호·주문 내역 |
| 원인 | 온라인 식당 판매 서비스 무단 접근, 계정 악용 추정 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.22: 상급 기관 Cnous가 침입을 탐지했습니다. [보도]
- 12.23: 공개하고 서비스를 멈췄습니다. 결제 정보는 포함되지 않습니다. [보도]
- 3월 예약 플랫폼 유출(77만 4천 명)과의 관련은 확인되지 않았습니다. [보도]

## 2. 공격 기법

- 자료 조회에 쓰인 계정과 IP를 막고 접속 권한을 회수했습니다. [보도] ([Cyberattaque.org, Crous 3만 2천 명 정보 탈취 (프랑스어) (2026.12.29)](https://www.cyberattaque.org/cyberattaque-contre-les-crous-les-donnees-de-32-000-etudiants-derobees/))
- 대응으로 보아 정상 계정이 쓰인 것으로 보입니다. 기관은 수법을 밝히지 않았습니다. [추정] ([Cyberattaque.org, Crous 3만 2천 명 정보 탈취 (프랑스어) (2026.12.29)](https://www.cyberattaque.org/cyberattaque-contre-les-crous-les-donnees-de-32-000-etudiants-derobees/))
- 찾아본 곳: Cyberattaque.org. Cnous 공지 원문은 읽지 못함.

## 3. 재발 방지 점검 포인트

- **조회 계정:** 영수증을 조회하는 계정마다 하루 조회량을 제한합니다. (추정 경로 기준)
- **학생번호:** 영수증에는 학생번호를 넣지 않습니다.

## 참고 자료

- Cyberattaque.org, Crous 3만 2천 명 정보 탈취 (프랑스어) (2026.12.29): https://www.cyberattaque.org/cyberattaque-contre-les-crous-les-donnees-de-32-000-etudiants-derobees/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
