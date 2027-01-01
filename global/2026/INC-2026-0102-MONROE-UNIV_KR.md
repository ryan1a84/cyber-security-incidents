# [사고 기록] 먼로 대학교 Monroe University (미국)

> 한 줄 요약: 약 32만 명, SSN·여권번호·의료정보 유출. 2024년 12월 침입, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0102-MONROE-UNIV |
| 대상 | 먼로 대학교 Monroe University (미국) |
| 구분 | 해외 |
| 발생일 | 2024.12.23 |
| 공개일 | 1.2 |
| 유형 | 정보 유출 |
| 피해 | 약 32만 명 주민번호(SSN)·여권·의료정보 유출 |
| 원인 | 외부 침입, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 뉴욕의 먼로 대학교가 2024년 12월 시스템 침입으로 약 32만 명의 개인정보가 빠져나갔다고 1월 2일 통지문을 보냈습니다 [공식]. 침투 경로는 밝히지 않았고, 통지 뒤 집단소송이 제기됐습니다 [보도].

## 2. 공격 기법

- 침입은 2024년 12월 23일에 있었고, 민감정보가 든 파일은 2025년 9월 30일에야 확인했습니다. [공식] ([Security Magazine, 7 data breaches, exposures to know about: January 2026 (2026.2)](https://www.securitymagazine.com/articles/102110-7-data-breaches-exposures-to-know-about-january-2026))
- 통지문은 2026년 1월 2일 발송됐고 대상은 약 32만 명입니다. [공식] ([Security Magazine, 7 data breaches, exposures to know about: January 2026 (2026.2)](https://www.securitymagazine.com/articles/102110-7-data-breaches-exposures-to-know-about-january-2026))
- 유출 항목에는 이름·생년월일·SSN·운전면허·여권번호, 의료·건강보험 정보, 계정 자격증명, 금융계좌 정보, 학생 정보가 들어 있었습니다. [보도] ([Privacy Guides, Data Breach Roundup (Jan 9 – Jan 15, 2026) (2026.1)](https://www.privacyguides.org/news/2026/01/16/data-breach-roundup-jan-9-jan-15-2026/))
- 통지 뒤 대학을 상대로 소송이 제기됐습니다. [보도] ([Security Magazine, 7 data breaches, exposures to know about: January 2026 (2026.2)](https://www.securitymagazine.com/articles/102110-7-data-breaches-exposures-to-know-about-january-2026))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: Security Magazine 1월 정리, Privacy Guides 주간 정리(BleepingComputer 인용).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 학사·재무 시스템에 닿는 외부 접속 경로와 관리자 계정부터 점검합니다.
- **탐지 지연:** 침입(2024.12)부터 데이터 확인(2025.9)까지 9개월이 걸렸으므로, 파일 서버 대량 접근 로그를 상시 분석합니다.

## 참고 자료

- Security Magazine, 7 data breaches, exposures to know about: January 2026 (2026.2): https://www.securitymagazine.com/articles/102110-7-data-breaches-exposures-to-know-about-january-2026
- Privacy Guides, Data Breach Roundup (Jan 9 – Jan 15, 2026) (2026.1): https://www.privacyguides.org/news/2026/01/16/data-breach-roundup-jan-9-jan-15-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
