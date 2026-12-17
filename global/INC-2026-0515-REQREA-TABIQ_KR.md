# [사고 기록] 레크레아 (호텔 체크인 시스템 tabiq, 일본)

> 한 줄 요약: 호텔 투숙객 여권·운전면허증·셀피 100만 건 이상 노출. S3 버킷 공개 설정.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0515-REQREA-TABIQ |
| 대상 | 레크레아 (호텔 체크인 시스템 tabiq, 일본) |
| 구분 | 해외 |
| 발생일 | 2020년 초부터 누적 |
| 공개일 | 5.15 |
| 유형 | 정보 노출 |
| 피해 | 여권·운전면허증·얼굴 사진 100만 건 이상 공개 |
| 원인 | AWS S3 버킷 공개 설정 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일본 여러 호텔이 쓰는 얼굴 인식 체크인 시스템 tabiq의 저장소가 비밀번호 없이 열려 있던 사실이 5월 15일 테크크런치 보도로 알려졌습니다 [보도]. 시스템 업체 한 곳의 실수로 여러 호텔 투숙객 신분증이 노출됐습니다 [추정].

## 2. 공격 기법

- 레크레아의 아마존 S3 버킷이 공개로 설정돼, 버킷 이름(tabiq)만 알면 누구나 브라우저로 볼 수 있었습니다. [보도] ([TechCrunch, A hotel check-in system left a million passports and driver's licenses open for anyone to see (2026.05.15)](https://techcrunch.com/2026/05/15/a-hotel-check-in-system-left-a-million-passports-and-drivers-licenses-open-for-anyone-to-see/))
- 여권·운전면허증·셀피 인증 사진 100만 건 이상이 2020년 초부터 쌓여 있었습니다. [보도] ([TechCrunch, A hotel check-in system left a million passports and driver's licenses open for anyone to see (2026.05.15)](https://techcrunch.com/2026/05/15/a-hotel-check-in-system-left-a-million-passports-and-drivers-licenses-open-for-anyone-to-see/))
- 공개 클라우드 저장소 검색 엔진 GrayHatWarfare에도 색인돼 있었습니다. [보도] ([TechCrunch, A hotel check-in system left a million passports and driver's licenses open for anyone to see (2026.05.15)](https://techcrunch.com/2026/05/15/a-hotel-check-in-system-left-a-million-passports-and-drivers-licenses-open-for-anyone-to-see/))
- 회사는 버킷이 어떻게 공개됐는지 모른다고 했고, 연락을 받은 뒤 잠갔습니다. [보도] ([TechCrunch, A hotel check-in system left a million passports and driver's licenses open for anyone to see (2026.05.15)](https://techcrunch.com/2026/05/15/a-hotel-check-in-system-left-a-million-passports-and-drivers-licenses-open-for-anyone-to-see/))

## 3. 재발 방지 점검 포인트

- **클라우드 저장소:** 계정 단위 퍼블릭 액세스 차단을 켜고, 공개 버킷을 매일 자동 점검합니다.
- **신분증 사본:** 체크인 확인이 끝난 신분증·얼굴 사진은 법정 보관 기간 뒤 지웁니다.

## 참고 자료

- TechCrunch, A hotel check-in system left a million passports and driver's licenses open for anyone to see (2026.05.15): https://techcrunch.com/2026/05/15/a-hotel-check-in-system-left-a-million-passports-and-drivers-licenses-open-for-anyone-to-see/
- Privacy Guides, Data Breach Roundup (May 15 - 21, 2026) (2026.05.22): https://www.privacyguides.org/news/2026/05/22/data-breach-roundup-may-15-21-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
