# [사고 기록] UK Visa Portal (영국 비자 신청 대행 사이트, 영국)

> 한 줄 요약: 영국 비자 신청자 여권·셀피 10만 건 이상 노출. 공개 저장소와 백엔드 버그.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0526-UK-VISA-PORTAL |
| 대상 | UK Visa Portal (영국 비자 신청 대행 사이트, 영국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 5.26 |
| 유형 | 정보 노출 |
| 피해 | 여권·셀피 등 문서 10만 건 이상 노출 |
| 원인 | S3 버킷 파일 목록 노출 버그 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 정부와 무관한 영국 비자 신청 대행 사이트가 신청자 여권·셀피를 노출한 사실이 5월 26일 테크크런치 보도로 알려졌습니다 [보도]. 운영사는 UAE 소재라고 내세우지만 확인되지 않았습니다 [보도].

## 2. 공격 기법

- 데이터는 아마존 저장소 버킷에 있었고, 파일 주소만 알면 누구나 열 수 있었습니다. [보도] ([TechCrunch, UK visa portal spilled thousands of applicants' passports and selfies online (2026.05.26)](https://techcrunch.com/2026/05/26/uk-visa-portal-spilled-thousands-of-applicants-passports-and-selfies-online-and-hasnt-fixed-the-leak/))
- 웹사이트 백엔드 버그로 버킷 파일 목록까지 볼 수 있었다고 제보자가 밝혔습니다. [보도] ([TechCrunch, UK visa portal spilled thousands of applicants' passports and selfies online (2026.05.26)](https://techcrunch.com/2026/05/26/uk-visa-portal-spilled-thousands-of-applicants-passports-and-selfies-online-and-hasnt-fixed-the-leak/))
- 노출 문서는 10만 건 이상이고, 사진 다수에 집 주소를 알 수 있을 만큼 정밀한 위치 정보가 들어 있었습니다. [보도] ([TechCrunch, UK visa portal spilled thousands of applicants' passports and selfies online (2026.05.26)](https://techcrunch.com/2026/05/26/uk-visa-portal-spilled-thousands-of-applicants-passports-and-selfies-online-and-hasnt-fixed-the-leak/))
- 회사는 취약점 신고 창구가 없었고, 보도 뒤 하룻밤 사이 막았지만 변호사·홍보대행사로만 응대했습니다. [보도] ([TechCrunch, UK visa portal spilled thousands of applicants' passports and selfies online (2026.05.26)](https://techcrunch.com/2026/05/26/uk-visa-portal-spilled-thousands-of-applicants-passports-and-selfies-online-and-hasnt-fixed-the-leak/))

## 3. 재발 방지 점검 포인트

- **신분증 파일 저장소:** 객체 URL을 추측할 수 없게 하고, 서명된 짧은 수명 URL로만 내려줍니다.
- **업로드 사진:** 신분증·셀피 업로드 때 EXIF 위치 정보를 지웁니다.
- **신고 창구:** security.txt 등 취약점 신고 경로를 공개해 둡니다.

## 참고 자료

- TechCrunch, UK visa portal spilled thousands of applicants' passports and selfies online (2026.05.26): https://techcrunch.com/2026/05/26/uk-visa-portal-spilled-thousands-of-applicants-passports-and-selfies-online-and-hasnt-fixed-the-leak/
- Privacy Guides, Data Breach Roundup (May 22 - 28, 2026) (2026.05.29): https://www.privacyguides.org/news/2026/05/29/data-breach-roundup-may-22-28-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
