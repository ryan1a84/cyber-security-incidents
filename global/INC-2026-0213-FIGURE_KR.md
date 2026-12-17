# [사고 기록] Figure Technology Solutions (미국)

> 한 줄 요약: 고객 약 96.7만 명 이름·주소·생년월일 유출. 직원 대상 사회공학으로 계정 탈취.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0213-FIGURE |
| 대상 | Figure Technology Solutions (미국) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.13 |
| 유형 | 정보 유출 |
| 피해 | 고객 약 96.7만 명 이름·주소·생년월일 유출 |
| 원인 | 직원 대상 사회공학으로 계정 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 블록체인 기반 대출 핀테크 Figure가 직원 한 명이 사회공학 공격에 속아 파일이 유출됐다고 확인했습니다 [공식]. ShinyHunters가 몸값 거절 뒤 2.5GB를 공개했고, 연구자 분석으로 고유 이메일 약 96.7만 개가 확인됐습니다 [보도].

## 2. 공격 기법

- 회사는 직원이 사회공학 공격에 속아 '제한된 수의 파일'을 도난당했다고 밝혔습니다. [공식] ([TechCrunch, Fintech lending giant Figure confirms data breach (2026.2)](https://techcrunch.com/2026/02/13/fintech-lending-giant-figure-confirms-data-breach/))
- ShinyHunters는 Okta SSO 고객을 노린 캠페인으로 Figure도 뚫었다고 주장했지만, 회사는 확인하지 않았습니다. [주장] ([TechCrunch, Fintech lending giant Figure confirms data breach (2026.2)](https://techcrunch.com/2026/02/13/fintech-lending-giant-figure-confirms-data-breach/))
- 유출 자료에는 고객 이름, 집 주소, 생년월일, 전화번호가 들어 있었습니다. [보도] ([TechCrunch, Fintech lending giant Figure confirms data breach (2026.2)](https://techcrunch.com/2026/02/13/fintech-lending-giant-figure-confirms-data-breach/))
- 공개된 자료에서 고유 이메일 주소 96만 7,200개가 확인됐습니다. [보도] ([SOCRadar, Major Cyber Attacks of February 2026 (2026.3)](https://socradar.io/blog/major-cyber-attacks-february-2026/))

## 3. 재발 방지 점검 포인트

- **SSO 계정:** 헬프데스크·전화를 통한 비밀번호·MFA 초기화에 본인 확인 절차를 강화하고, 피싱에 강한 FIDO2 인증을 씁니다.
- **이상 다운로드:** 한 계정이 고객 파일을 대량으로 내려받는 행위를 실시간으로 탐지합니다.
- **피해 줄이기:** 고객 원장 파일 접근 권한을 업무별로 좁혀 계정 하나로 전체가 나가지 않게 합니다.

## 참고 자료

- TechCrunch, Fintech lending giant Figure confirms data breach (2026.2): https://techcrunch.com/2026/02/13/fintech-lending-giant-figure-confirms-data-breach/
- SOCRadar, Major Cyber Attacks of February 2026 (2026.3): https://socradar.io/blog/major-cyber-attacks-february-2026/
- Privacy Guides, Data Breach Roundup (Feb 13 – Feb 19, 2026) (2026.2): https://www.privacyguides.org/posts/2026/02/20/data-breach-roundup-feb-6-feb-12-2026-2

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
