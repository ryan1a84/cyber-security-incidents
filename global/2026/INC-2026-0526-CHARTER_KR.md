# [사고 기록] 차터 커뮤니케이션즈 (스펙트럼, 미국)

> 한 줄 요약: 고객 정보 유출 확인, 4천만 건 주장(HIBP 490만 계정). 보이스피싱 SSO 탈취 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0526-CHARTER |
| 대상 | 차터 커뮤니케이션즈 (스펙트럼, 미국) |
| 구분 | 해외 |
| 발생일 | 4.1 (공격자 주장) |
| 공개일 | 5.26 |
| 유형 | 정보 유출 |
| 피해 | 고객 정보 유출, HIBP 집계 490만 계정 |
| 원인 | 보이스피싱으로 직원 SSO 계정 탈취 주장 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 통신사 차터(스펙트럼)가 5월 26일 ShinyHunters의 유출 협박 뒤 사고를 확인했습니다 [공식]. 민감 개인정보와 통신 가입 정보(CPNI)는 빠져나가지 않았다고 했습니다 [공식].

## 2. 공격 기법

- 차터는 상황을 알고 있고 보안 절차에 따라 관계 당국에 알리고 있다고 했습니다. [공식] ([BleepingComputer, Charter confirms data breach after ShinyHunters extortion threat (2026.05.26)](https://www.bleepingcomputer.com/news/security/charter-confirms-data-breach-after-shinyhunters-extortion-threat/))
- ShinyHunters는 4월 1일 보이스피싱으로 직원의 Microsoft Entra 계정을 탈취하고 세일즈포스에서 고객 기록을 내려받았다고 주장했습니다. [주장] ([BleepingComputer, Charter confirms data breach after ShinyHunters extortion threat (2026.05.26)](https://www.bleepingcomputer.com/news/security/charter-confirms-data-breach-after-shinyhunters-extortion-threat/))
- 공격자는 이름·이메일·주소·전화번호·요금제·상담 티켓과 일부 CPNI를 포함해 4천만 건이라고 주장했습니다. [주장] ([BleepingComputer, Charter confirms data breach after ShinyHunters extortion threat (2026.05.26)](https://www.bleepingcomputer.com/news/security/charter-confirms-data-breach-after-shinyhunters-extortion-threat/))
- 이후 공개된 데이터를 HIBP가 490만 계정으로 집계했습니다. [보도] ([Privacy Guides, Data Breach Roundup (May 29 - June 4, 2026) (2026.06.05)](https://www.privacyguides.org/news/2026/06/05/data-breach-roundup-may-29-june-4-2026/))

## 3. 재발 방지 점검 포인트

- **헬프데스크·SSO:** 전화로 들어온 MFA 재설정·기기 등록 요청은 다른 채널로 본인 확인합니다 (추정 경로 기준).
- **SaaS 대량 내보내기:** 세일즈포스 등 CRM의 대량 export·API 조회를 경보로 받습니다 (추정 경로 기준).

## 참고 자료

- BleepingComputer, Charter confirms data breach after ShinyHunters extortion threat (2026.05.26): https://www.bleepingcomputer.com/news/security/charter-confirms-data-breach-after-shinyhunters-extortion-threat/
- Privacy Guides, Data Breach Roundup (May 22 - 28, 2026) (2026.05.29): https://www.privacyguides.org/news/2026/05/29/data-breach-roundup-may-22-28-2026/
- Privacy Guides, Data Breach Roundup (May 29 - June 4, 2026) (2026.06.05): https://www.privacyguides.org/news/2026/06/05/data-breach-roundup-may-29-june-4-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
