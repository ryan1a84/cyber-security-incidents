# [사고 기록] 퀸즐랜드주 법무부 (업무 문서, 호주)

> 한 줄 요약: 문서 약 1만 1,300건 접근, 범죄 피해자·증인 관련 민감 사안 12건 포함. IT 직원을 사칭한 팀즈 통화에 화면과 로그인 정보 공유.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1212-QLD-JUSTICE |
| 대상 | 퀸즐랜드주 법무부 (업무 문서, 호주) |
| 구분 | 해외 |
| 발생일 | 12.9 |
| 공개일 | 12.12 |
| 유형 | 보이스피싱 |
| 피해 | 문서 약 1만 1,300건 접근, 범죄 피해자·증인 관련 민감 사안 12건 포함 |
| 원인 | IT 직원을 사칭한 팀즈 통화에 화면과 로그인 정보 공유 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.9: 직원 7명이 IT 직원을 사칭한 팀즈 전화를 받았습니다. 한 명이 속은 직후 파일 내려받기가 시작됐습니다. [보도]
- 주류·도박 규제국, 법원, 공공후견인 사무소 등의 문서입니다. [공식]
- 법률구조 문서 약 800건도 포함됩니다. [보도]

## 2. 공격 기법

- 공격자는 팀즈 통화로 직원이 화면과 로그인 정보를 공유하게 했습니다. [보도] ([ABC News, Victims' and witnesses' confidential information accessed (2026.12.12)](https://www.abc.net.au/news/2026-12-12/victims-witnesses-information-accessed-justice-dept-scam/107492478))
- 주 정부는 시스템 취약점이 아니라 사기와 사람의 실수라고 설명했습니다. [보도] ([ABC News, Victims' and witnesses' confidential information accessed (2026.12.12)](https://www.abc.net.au/news/2026-12-12/victims-witnesses-information-accessed-justice-dept-scam/107492478))
- 찾아본 곳: 퀸즐랜드주 정부 공지, ABC News.

## 3. 재발 방지 점검 포인트

- **팀즈 외부 통화:** 외부 테넌트의 통화와 채팅을 기본 차단하고 필요한 곳만 엽니다.
- **헬프데스크:** IT 부서는 먼저 전화해 로그인 정보를 묻지 않는다는 원칙을 알리고, 걸려 온 전화는 내선으로 다시 겁니다.

## 참고 자료

- 퀸즐랜드주 정부, 사이버 사고 대응 현황 (2026.12.29): https://www.cdsb.qld.gov.au/news/cyber-response
- ABC News, Victims' and witnesses' confidential information accessed (2026.12.12): https://www.abc.net.au/news/2026-12-12/victims-witnesses-information-accessed-justice-dept-scam/107492478

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
