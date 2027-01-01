# [사고 기록] Revolut (영국)

> 한 줄 요약: 실제 정부기관 이메일 도메인에서 온 가짜 정보 요청에 응해 고객 신분증 사본 등을 넘김. 시스템 침해는 없음.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0912-REVOLUT |
| 대상 | Revolut (영국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 9.12 |
| 유형 | 정보 유출 |
| 피해 | 일부 고객 신분증 사본·거래내역 제3자 제공 |
| 원인 | 정부기관 도메인 메일로 위장한 정보 제공 요청 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Revolut는 30여 나라에서 은행 영업을 하는 영국 핀테크입니다. 정부기관을 사칭한 정보 제공 요청에 속아 일부 고객 정보를 무단 제3자에게 넘겼다고 9월 12일 확인했습니다 [공식]. 시스템과 고객 자금은 영향이 없었다고 했습니다 [공식].

## 2. 공격 기법

- Revolut는 실제 정부기관 이메일 도메인에서 온 가짜 정보 제공 요청에 응해 고객 정보를 넘겼다며 '정교한 외부 사칭 사기'라고 설명했습니다. [공식] ([TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9)](https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/))
- 넘어간 정보는 생년월일·주소·이메일·전화번호·여권·운전면허 사본이고, 인증용 셀피·거래명세·거래내역도 포함됐을 수 있습니다. [공식] ([TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9)](https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/))
- 기관 이름, 메일함이 탈취됐는지, 피해 고객 수는 밝히지 않았고 '제한된' 수라고만 했습니다. [공식] ([TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9)](https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/))
- 고액 자산가를 노린 것으로 보인다는 보안 연구자 주장이 있습니다. [주장] ([TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9)](https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/))
- 정부 도메인을 쓸 수 있었던 건 기관 메일 계정이 탈취됐기 때문으로 보입니다. [추정] ([TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9)](https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/))

## 3. 재발 방지 점검 포인트

- **수사기관 정보 요청:** 메일로 온 요청은 기관 대표 번호·전용 포털로 따로 확인한 뒤에만 회신합니다. (추정 경로 기준)
- **요청 이상 탐지:** 같은 기관에서 고액 고객 위주 요청이 짧은 기간에 몰리면 보류합니다.
- **제공 범위:** 요청 근거에 맞는 최소 항목만 내보내고 셀피·신분증 원본은 별도 승인을 거칩니다.

## 참고 자료

- TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9.12): https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/
- Privacy Guides, Data Breach Roundup (Sep 11 - 17, 2026) (2026.9.18): https://www.privacyguides.org/news/2026/09/18/data-breach-roundup-sep-11-17-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
