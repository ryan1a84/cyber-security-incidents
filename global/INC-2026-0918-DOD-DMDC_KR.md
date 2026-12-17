# [사고 기록] 미 국방인력데이터센터(DMDC) (미국)

> 한 줄 요약: 국방부 인사 DB 운영 기관의 파일 공유 서버 취약점으로 약 300만 명 SSN 유출. 9개월 동안 몰랐음.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0918-DOD-DMDC |
| 대상 | 미 국방인력데이터센터(DMDC) (미국) |
| 구분 | 해외 |
| 발생일 | 2025.10 |
| 공개일 | 9.18 |
| 유형 | 정보 유출 |
| 피해 | 생존 276만·사망 29.4만 명 SSN·인사정보 유출 |
| 원인 | 파일 공유 시스템 취약점, 9개월간 탐지 못함 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- DMDC는 미 국방부 군인·군무원·퇴역자·가족 인사 기록을 관리하는 기관입니다. 9월 18일자 통지문으로 파일 공유 시스템 침해가 알려졌고 [공식], 국방부 관계자는 생존자 276만 명과 사망자 29만 4천 명이 영향을 받았다고 했습니다 [보도].

## 2. 공격 기법

- DMDC 통지문은 파일 공유 시스템의 보안 취약점으로 무단 접근이 일어났고, 서버에 암호화되지 않은 개인정보가 있었다고 적었습니다. [공식] ([SecurityWeek, Pentagon personnel agency data breach impacts 3 million people (2026.9)](https://www.securityweek.com/pentagon-personnel-agency-data-breach-impacts-3-million-people/))
- 무단 접근은 2025년 10월부터 2026년 7월 16일 발견 때까지 약 9개월 이어졌고, 시스템은 패치 후 복구됐습니다. [공식] ([SecurityWeek, Pentagon personnel agency data breach impacts 3 million people (2026.9)](https://www.securityweek.com/pentagon-personnel-agency-data-breach-impacts-3-million-people/))
- 유출 항목은 SSN, 이름, 생년월일, 연락처, 인적 사항, 군 특기 등입니다. [공식] ([SecurityWeek, Pentagon personnel agency data breach impacts 3 million people (2026.9)](https://www.securityweek.com/pentagon-personnel-agency-data-breach-impacts-3-million-people/))
- 국방부 관계자는 '소수의 무단 사용자'가 접근했다고만 했고, 취약점 제품명·종류는 밝히지 않았습니다. [보도] ([ABC News(ABC7 NY), Pentagon breach exposed sensitive data on nearly 3 million people (2026.9)](https://abc7ny.com/story/pentagon-news-breach-exposed-sensitive-data-3-million-people/19888280/))

## 3. 재발 방지 점검 포인트

- **파일 공유 서버:** 외부에서 닿는 파일 공유 제품을 자산 목록에 올리고 보안 패치를 먼저 적용합니다.
- **장기 잠복 탐지:** 대량 파일 조회·외부 전송을 평소 기준과 비교해 몇 달씩 숨어 있는 접근을 잡습니다.
- **저장 데이터:** SSN 같은 식별번호는 암호화해 저장하고 파일 공유 서버에 원본을 두지 않습니다.

## 참고 자료

- SecurityWeek, Pentagon personnel agency data breach impacts 3 million people (2026.9.29): https://www.securityweek.com/pentagon-personnel-agency-data-breach-impacts-3-million-people/
- ABC News(ABC7 NY), Pentagon breach exposed sensitive data on nearly 3 million people (2026.9.29): https://abc7ny.com/story/pentagon-news-breach-exposed-sensitive-data-3-million-people/19888280/
- Kaseya, The week in breach news 09/30/26 (2026.9.30): https://www.kaseya.com/blog/the-week-in-breach-news-09-30-26/
- Privacy Guides, Data Breach Roundup (Sep 25 - Oct 1, 2026) (2026.10.2): https://www.privacyguides.org/news/2026/10/02/data-breach-roundup-sep-25-oct-1-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
