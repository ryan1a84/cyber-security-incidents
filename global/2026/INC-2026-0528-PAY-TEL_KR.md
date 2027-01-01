# [사고 기록] 페이텔 (교정시설 통화 서비스, 미국)

> 한 줄 요약: 수용자 가족 등 통화 이용자 신분증 30만 건 이상 노출. 애저 저장소 무인증 공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0528-PAY-TEL |
| 대상 | 페이텔 (교정시설 통화 서비스, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 (5.7 제보) |
| 공개일 | 5.28 |
| 유형 | 정보 노출 |
| 피해 | 운전면허증 등 신분증 30만 건 이상 노출 |
| 원인 | 애저 스토리지 비밀번호 없이 공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 교정시설 통화 서비스 페이텔의 저장소가 비밀번호 없이 열려 있던 사실이 5월 28일 테크크런치 보도로 알려졌습니다 [보도]. 회사는 공식 인정하지 않았습니다 [보도].

## 2. 공격 기법

- 마이크로소프트 애저에 둔 저장 서버가 비밀번호 없이 웹에 열려 있었습니다. [보도] ([TechCrunch, A security lapse at prison payphone service Pay Tel exposed over 300,000 callers' driver's licenses (2026.05.28)](https://techcrunch.com/2026/05/28/a-security-lapse-at-prison-payphone-service-pay-tel-publicly-exposed-over-300000-callers-drivers-licenses/))
- 운전면허증 등 신분증 사본 30만 건 이상, 위치 정보가 담긴 프로필 사진, 수용자 문자·메모·금융 기록이 들어 있었습니다. [보도] ([TechCrunch, A security lapse at prison payphone service Pay Tel exposed over 300,000 callers' driver's licenses (2026.05.28)](https://techcrunch.com/2026/05/28/a-security-lapse-at-prison-payphone-service-pay-tel-publicly-exposed-over-300000-callers-drivers-licenses/))
- 업가드(UpGuard)가 5월 7일 알렸고, 며칠 뒤 서버가 잠겼습니다. [보도] ([TechCrunch, A security lapse at prison payphone service Pay Tel exposed over 300,000 callers' driver's licenses (2026.05.28)](https://techcrunch.com/2026/05/28/a-security-lapse-at-prison-payphone-service-pay-tel-publicly-exposed-over-300000-callers-drivers-licenses/))
- 2025년 6월 랜섬웨어에 이어 2년 사이 두 번째 사고입니다. [보도] ([TechCrunch, A security lapse at prison payphone service Pay Tel exposed over 300,000 callers' driver's licenses (2026.05.28)](https://techcrunch.com/2026/05/28/a-security-lapse-at-prison-payphone-service-pay-tel-publicly-exposed-over-300000-callers-drivers-licenses/))

## 3. 재발 방지 점검 포인트

- **클라우드 저장소:** 애저 스토리지 익명 접근을 구독 단위 정책으로 막고 공개 컨테이너를 자동 점검합니다.
- **외부 제보 대응:** 제보를 받으면 바로 막고 이용자·규제기관 통지 여부를 정하는 절차를 둡니다.

## 참고 자료

- TechCrunch, A security lapse at prison payphone service Pay Tel exposed over 300,000 callers' driver's licenses (2026.05.28): https://techcrunch.com/2026/05/28/a-security-lapse-at-prison-payphone-service-pay-tel-publicly-exposed-over-300000-callers-drivers-licenses/
- Privacy Guides, Data Breach Roundup (May 22 - 28, 2026) (2026.05.29): https://www.privacyguides.org/news/2026/05/29/data-breach-roundup-may-22-28-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
