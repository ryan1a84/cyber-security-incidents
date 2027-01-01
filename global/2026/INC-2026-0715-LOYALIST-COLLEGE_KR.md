# [사고 기록] 로열리스트 칼리지 (Loyalist College, 캐나다)

> 한 줄 요약: 온타리오 공립 칼리지 랜섬웨어로 메일·온라인 수업·학자금 시스템 중단. 개인정보 파일 접근 확인.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0715-LOYALIST-COLLEGE |
| 대상 | 로열리스트 칼리지 (Loyalist College, 캐나다) |
| 구분 | 해외 |
| 발생일 | 7.9 |
| 공개일 | 7.15 |
| 유형 | 랜섬웨어 |
| 피해 | 메일·온라인 수업 중단, 개인정보 파일 접근 |
| 원인 | 랜섬웨어 공격, 침투 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 캐나다 온타리오의 로열리스트 칼리지가 7월 9일(목) 사이버 공격을 발견했습니다 [공식].
- 메일·인터넷·온라인 수업·학자금 등 망 전체가 멈췄다가 7월 말 모두 복구됐습니다.
- 공개일 7.15는 7.31 기사가 가리킨 지역 매체 첫 보도일 기준입니다(그 기사는 열어 보지 못함).

## 2. 공격 기법

- 학교는 랜섬웨어 공격자가 관여했고 사고는 진압됐다고 밝혔습니다. [공식] ([Quinte News, Loyalist College returns to normal following cyber attack (2026.07)](https://www.quintenews.com/2026/07/31/loyalist-college-returns-to-normal-following-cyber-attack/))
- "권한 없는 제3자가 개인정보가 담긴 파일에 접근했다"고 확인했습니다. 대상과 항목은 아직 파악 중입니다. [공식] ([Quinte News, Loyalist College returns to normal following cyber attack (2026.07)](https://www.quintenews.com/2026/07/31/loyalist-college-returns-to-normal-following-cyber-attack/))
- 찾아본 곳: Quinte News, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 학내 원격 접속 장비와 교직원 계정 다중 인증 적용 범위부터 점검합니다.
- **학사 연속성:** 방학 중이라도 수업·학자금 업무를 이어 갈 대체 연락 수단을 준비합니다.

## 참고 자료

- Quinte News, Loyalist College returns to normal following cyber attack (2026.7.31): https://www.quintenews.com/2026/07/31/loyalist-college-returns-to-normal-following-cyber-attack/
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
