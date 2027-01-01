# [사고 기록] CarGurus (미국)

> 한 줄 요약: 1,250만 계정 연락처·주소·금융 사전심사 정보. 무단 접근, 경로 미공개(ShinyHunters 소행 보도).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0224-CARGURUS |
| 대상 | CarGurus (미국) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.24 |
| 유형 | 정보 유출 |
| 피해 | 1,250만 계정 연락처·주소·금융 사전심사 정보 |
| 원인 | 무단 접근, 경로 미공개(ShinyHunters 소행 보도) |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 중고차 거래 플랫폼 CarGurus가 사이버 보안 사고를 겪었고 현재는 차단했다고 확인했습니다 [공식]. Have I Been Pwned 집계로 1,250만 계정이 노출됐고, 소행 집단으로 ShinyHunters가 지목됩니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 회사는 사고가 차단됐고 딜러 데이터 피드·API·핵심 시스템에는 영향이 없다고 밝혔습니다. [공식] ([TechCrunch, CarGurus data breach affects 12.5 million accounts (2026.2)](https://techcrunch.com/2026/02/24/cargurus-data-breach-affects-12-5-million-accounts))
- 유출 항목엔 이름·이메일·전화번호·집 주소와 금융 사전심사(prequalification) 신청 정보, 딜러 계정 정보가 포함됐습니다. [보도] ([TechCrunch, CarGurus data breach affects 12.5 million accounts (2026.2)](https://techcrunch.com/2026/02/24/cargurus-data-breach-affects-12-5-million-accounts))
- 6.1GB 압축 파일이 공개됐고, 약 70%는 처음 노출된 주소라는 분석이 나왔습니다. [보도] ([SOCRadar, Major Cyber Attacks of February 2026 (2026.3)](https://socradar.io/blog/major-cyber-attacks-february-2026/))
- 찾아본 곳: TechCrunch 보도(회사 입장 포함), SOCRadar 2월 정리, CM-Alliance 2월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 같은 시기 ShinyHunters 수법에 맞춰 헬프데스크 계정 초기화 절차와 SaaS·SSO 계정 권한을 점검합니다.
- **피해 줄이기:** 금융 사전심사 정보처럼 민감한 데이터는 일반 회원 DB와 분리해 보관합니다.

## 참고 자료

- TechCrunch, CarGurus data breach affects 12.5 million accounts (2026.2): https://techcrunch.com/2026/02/24/cargurus-data-breach-affects-12-5-million-accounts
- SOCRadar, Major Cyber Attacks of February 2026 (2026.3): https://socradar.io/blog/major-cyber-attacks-february-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
