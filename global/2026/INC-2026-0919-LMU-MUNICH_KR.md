# [사고 기록] 뮌헨대학교(LMU) 학생 등록 시스템 (독일)

> 한 줄 요약: 학생 등록 기본 데이터가 무단 접근으로 빠져나간 것으로 판단. 계좌·건강보험번호 포함, 인원·경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0919-LMU-MUNICH |
| 대상 | 뮌헨대학교(LMU) 학생 등록 시스템 (독일) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 9.19 |
| 유형 | 정보 유출 |
| 피해 | 학생 등록 정보(계좌·건강보험번호 등) 유출 추정 |
| 원인 | IT 시스템 공격, 침투 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 뮌헨 루트비히 막시밀리안 대학교(LMU)는 9월 19일 학생 등록 데이터 무단 접근을 공지했습니다 [공식]. 해당 서버를 망에서 떼어 냈고 등록 업무가 잠시 멈췄으며, 바이에른주 범죄수사청이 수사 중입니다 [공식].

## 2. 공격 기법

- 무단 행위자가 학생 등록 기본 데이터에 접근했고, 대학은 데이터가 빠져나간 것으로 보고 있다고 밝혔습니다. [공식] ([LMU München, Information about a personal data breach (2026.9)](https://www.lmu.de/en/newsroom/news-overview/news/information-about-a-personal-data-breach-f446c16e.html))
- 대상 항목은 이름·생년월일·주소·연락처, IBAN 등 계좌 정보, 건강보험 번호, 학자금(BAföG) 번호, 학력, 일부 휴학 사유(GDPR 9조 민감정보)입니다. [공식] ([LMU München, Information about a personal data breach (2026.9)](https://www.lmu.de/en/newsroom/news-overview/news/information-about-a-personal-data-breach-f446c16e.html))
- 피해 인원은 공지에 없고, 약 60만 건이라는 정리 자료가 있습니다. [보도] ([GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10)](https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: LMU 공지, GRC Solutions 9월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 계좌·건강보험 번호를 모으는 학사 등록 서버는 외부 노출 지점과 관리자 계정부터 점검합니다.
- **민감정보 분리:** 휴학 사유 같은 민감정보는 등록 기본 DB와 떼어 따로 접근 통제합니다.

## 참고 자료

- LMU München, Information about a personal data breach (2026.9.19): https://www.lmu.de/en/newsroom/news-overview/news/information-about-a-personal-data-breach-f446c16e.html
- GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10): https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
