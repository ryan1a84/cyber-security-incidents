# [사고 기록] 카디널 서비시즈 (인사·급여 대행사, 미국)

> 한 줄 요약: 두 차례 침해로 14만 2,323명 유출 통지. 랜섬웨어 조직 2곳이 각각 주장, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0521-CARDINAL-SERVICES |
| 대상 | 카디널 서비시즈 (인사·급여 대행사, 미국) |
| 구분 | 해외 |
| 발생일 | 2025.6.30 (2차 2025.8.8) |
| 공개일 | 5.21 |
| 유형 | 정보 유출 |
| 피해 | 14만 2,323명 개인정보, 두 차례 침해 |
| 원인 | 두 차례 무단 접근, 랜섬웨어 조직 2곳 주장 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 오리건주 인사·급여 대행사 카디널 서비시즈가 5월 21일께 두 차례 침해로 14만 2,323명에게 유출 통지를 냈습니다 [공식]. 고객사 직원 급여·인사 자료를 다루는 업체입니다 [보도].

## 2. 공격 기법

- 회사는 2025년 6월 30일께 무단 접근을 알게 됐고, 조사 중이던 8월 8일 추가 무단 접근을 찾았다고 밝혔습니다. [공식] ([Comparitech, Oregon employment firm notifies 142,000 people of two data breaches claimed by ransomware gangs (2026.05)](https://www.comparitech.com/news/oregon-employment-firm-notifies-142000-people-of-two-data-breaches-claimed-by-ransomware-gangs/))
- 통지문의 유출 항목은 가려져 있지만, 신원 도용 모니터링을 제공해 사회보장번호가 포함됐을 가능성이 있습니다. [추정] ([Comparitech, Oregon employment firm notifies 142,000 people of two data breaches claimed by ransomware gangs (2026.05)](https://www.comparitech.com/news/oregon-employment-firm-notifies-142000-people-of-two-data-breaches-claimed-by-ransomware-gangs/))
- Rhysida가 1차 공격을, INC가 2차 공격(140GB)을 주장했고 회사는 두 주장 모두 확인하지 않았습니다. [주장] ([Comparitech, Oregon employment firm notifies 142,000 people of two data breaches claimed by ransomware gangs (2026.05)](https://www.comparitech.com/news/oregon-employment-firm-notifies-142000-people-of-two-data-breaches-claimed-by-ransomware-gangs/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Comparitech(메인주 법무장관 신고 통지문 인용), CM Alliance 5월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 원격 접속 장비와 관리자 계정부터 점검합니다.
- **재침투:** 1차 대응 뒤 공격자가 다시 들어왔습니다. 침해 뒤엔 모든 계정·키를 바꾸고 남은 거점을 다시 훑습니다.

## 참고 자료

- Comparitech, Oregon employment firm notifies 142,000 people of two data breaches claimed by ransomware gangs (2026.05.21): https://www.comparitech.com/news/oregon-employment-firm-notifies-142000-people-of-two-data-breaches-claimed-by-ransomware-gangs/
- CM Alliance, Biggest Cyber Attacks, Data Breaches & Ransomware Attacks of May 2026 (2026.06): https://cm-alliance.com/cybersecurity-blog/biggest-cyber-attacks-data-breaches-ransomware-attacks-of-may-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
