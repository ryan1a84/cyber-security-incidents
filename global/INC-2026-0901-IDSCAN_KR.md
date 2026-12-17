# [사고 기록] IDScan.net (미국)

> 한 줄 요약: 미국·캐나다 1.5억 명 넘는 운전면허 기록이 다크웹 검색 사이트에 올라옴. 회사는 클라우드에서 탈취됐다고 확인, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0901-IDSCAN |
| 대상 | IDScan.net (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 9.1 |
| 유형 | 정보 유출 |
| 피해 | 미·캐나다 1.5억 명+ 운전면허·신분증 정보 유출(보도) |
| 원인 | 클라우드 시스템 침해, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- IDScan.net은 공연장·주점·대마 판매점 등이 손님 신분증을 확인할 때 쓰는 신원 확인 서비스입니다. 9월 1일 다크웹에서 미·캐나다 1.5억 명 넘는 운전면허 기록을 누구나 검색할 수 있다는 보도가 나왔고, 회사는 9월 10일 클라우드 시스템에서 운전면허 정보가 탈취됐다고 확인했습니다 [공식]. 미 국방부도 인지했고 FBI가 수사 중입니다 [보도].

## 2. 공격 기법

- 회사는 9월 1일께 해킹 주장을 전달받았고, 같은 날 Brian Krebs가 1.5억 명 이상의 운전면허 기록을 검색할 수 있는 다크웹 사이트를 보도했습니다. [보도] ([TechCrunch, ID verification giant IDScan confirms data breach with more than 150 million driver's licenses stolen (2026.9)](https://techcrunch.com/2026/09/10/id-verification-giant-idscan-confirms-data-breach-with-more-than-150-million-drivers-licenses-stolen/))
- 회사는 해커가 자사 클라우드 시스템에서 운전면허 정보를 가져갔다고 확인하고, 해당자에게 통지 중이라고 밝혔습니다. [공식] ([TechCrunch, ID verification giant IDScan confirms data breach with more than 150 million driver's licenses stolen (2026.9)](https://techcrunch.com/2026/09/10/id-verification-giant-idscan-confirms-data-breach-with-more-than-150-million-drivers-licenses-stolen/))
- 유출 항목은 이름, 운전면허번호, 여권 등 다른 정부 발급 신분증 번호이고, 검색 사이트에선 사진도 볼 수 있었다고 합니다. [보도] ([TechCrunch, ID verification giant IDScan confirms data breach with more than 150 million driver's licenses stolen (2026.9)](https://techcrunch.com/2026/09/10/id-verification-giant-idscan-confirms-data-breach-with-more-than-150-million-drivers-licenses-stolen/))
- 1년 가까이 이어진 침해였다는 보도가 있지만, 클라우드에 어떻게 들어갔는지는 밝히지 않았습니다. [보도] ([TechCrunch, ID verification giant IDScan confirms data breach with more than 150 million driver's licenses stolen (2026.9)](https://techcrunch.com/2026/09/10/id-verification-giant-idscan-confirms-data-breach-with-more-than-150-million-drivers-licenses-stolen/))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: TechCrunch, Privacy Guides 주간 정리(9.4~10).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 신분증 스캔 원본은 확인 뒤 필요한 항목만 남기고 보관 기한을 짧게 잡습니다.
- **클라우드 저장소:** 신분증 이미지 저장소의 대량 조회·내보내기를 탐지하고 접근 키를 주기적으로 바꿉니다.

## 참고 자료

- TechCrunch, ID verification giant IDScan confirms data breach with more than 150 million driver's licenses stolen (2026.9.10): https://techcrunch.com/2026/09/10/id-verification-giant-idscan-confirms-data-breach-with-more-than-150-million-drivers-licenses-stolen/
- Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9.11): https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
