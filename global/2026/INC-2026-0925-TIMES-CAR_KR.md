# [사고 기록] 타임즈카 (일본)

> 한 줄 요약: 카셰어링 회원 660만 계정 정보와 운전면허 등 본인 확인 서류 이미지가 유출. 침입 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0925-TIMES-CAR |
| 대상 | 타임즈카 (일본) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 9.25 |
| 유형 | 정보 유출 |
| 피해 | 회원 660만 계정, 운전면허 이미지 등 유출 |
| 원인 | 외부 침입, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 타임즈카는 일본 카셰어링·렌터카 서비스입니다. 9월 25일 침해를 알렸고 28일 데이터 탈취를 확인했습니다 [공식]. 9월 초부터 9월 26일 차단 때까지 외부 접근이 이어졌습니다 [공식]. 카드 정보는 영향이 없었습니다 [공식].

## 2. 공격 기법

- 제3자가 9월 초부터 시스템에 접근했고, 회사는 9월 26일 무단 접근을 막았습니다. [공식] ([BleepingComputer, Times Car confirms data breach affecting 6.6 million user accounts (2026.9)](https://www.bleepingcomputer.com/news/security/times-car-confirms-data-breach-affecting-66-million-user-accounts/))
- 유출 대상은 현·전 회원과 법인 회원 약 660만 계정으로, 이름·주소·생년월일·연락처·운전면허 정보·본인 확인 서류 이미지·복원 불가 형태 비밀번호·연동 서비스 ID입니다. [공식] ([BleepingComputer, Times Car confirms data breach affecting 6.6 million user accounts (2026.9)](https://www.bleepingcomputer.com/news/security/times-car-confirms-data-breach-affecting-66-million-user-accounts/))
- 본인 확인 서류 약 160만 건에 접근됐다는 정리가 있습니다. [보도] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: BleepingComputer, Privacy Guides 주간 정리, CM Alliance 9월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 회원 DB와 신분증 이미지 저장소에 닿는 외부 경로·관리자 계정부터 점검합니다.
- **장기 접근 탐지:** 3주 가까이 이어진 접근이었던 만큼 신분증 이미지 대량 조회를 따로 경보로 잡습니다.

## 참고 자료

- BleepingComputer, Times Car confirms data breach affecting 6.6 million user accounts (2026.9.28): https://www.bleepingcomputer.com/news/security/times-car-confirms-data-breach-affecting-66-million-user-accounts/
- Privacy Guides, Data Breach Roundup (Sep 25 - Oct 1, 2026) (2026.10.2): https://www.privacyguides.org/news/2026/10/02/data-breach-roundup-sep-25-oct-1-2026/
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
