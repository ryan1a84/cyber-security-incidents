# [사고 기록] Liberty Mutual (주택보험 사진 제출 위탁사, 미국)

> 한 줄 요약: 주택 청구 사진·주소 등(16.5만 건 주장). 청구 사진 제출용 외부 위탁사 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1206-LIBERTY-MUTUAL-PHOTO-VENDOR |
| 대상 | Liberty Mutual (주택보험 사진 제출 위탁사, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.6 |
| 유형 | 정보 유출 |
| 피해 | 주택 청구 사진·주소 등(16.5만 건 주장) |
| 원인 | 청구 사진 제출용 외부 위탁사 침해, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 보험사 Liberty Mutual이 청구 사진 제출에 쓰는 외부 위탁사 사고를 확인했습니다 [공식].
- 갈취 조직 Redwire가 고객에게 직접 메일을 보내 유출 사실을 알렸습니다 [주장].

## 2. 공격 기법

- 회사는 '사진 제출에 쓰는 외부 위탁사에 영향을 준 상황'을 인지했다며 위탁사 접근을 중단했습니다. 위탁사 이름은 밝히지 않았습니다. [공식] ([BleepingComputer, Liberty Mutual investigates data breach after hackers email customers (2026.12)](https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/))
- 영향은 모바일 앱으로 주택 청구 사진을 낸 고객에 한정되고 자사 시스템 운영엔 영향이 없다고 했습니다. [공식] ([BleepingComputer, Liberty Mutual investigates data breach after hackers email customers (2026.12)](https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/))
- Redwire는 12월 4일(금) 고객에게 메일을 보내 보험 건 16.5만 건과 주택 내·외부 사진 25.7만 장(47GB)을 유출 사이트에 올렸다고 했습니다. [주장] ([BleepingComputer, Liberty Mutual investigates data breach after hackers email customers (2026.12)](https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/))
- 위탁사가 어떻게 뚫렸는지는 미공개입니다. Redwire는 University of Rochester Medical Center 유출도 주장해 공통 위탁사 여부가 거론됩니다. [보도] ([BleepingComputer, Liberty Mutual investigates data breach after hackers email customers (2026.12)](https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/))

## 3. 재발 방지 점검 포인트

- **사진 제출 위탁사:** 청구 사진 업체에 넘기는 주소·청구 내용을 최소화하고 보관 기한을 둡니다.
- **고객 직접 협박:** 공격자가 고객에게 직접 메일을 보내는 상황을 가정해 공지·상담 절차를 미리 만듭니다.

## 참고 자료

- BleepingComputer, Liberty Mutual investigates data breach after hackers email customers (2026.12.6): https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/
- Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12.11): https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
