# [사고 기록] Bluspark Global (미국)

> 한 줄 요약: 화물 플랫폼 무인증 API·평문 비밀번호로 고객 데이터 노출. 제보에 수주간 무응답.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0114-BLUSPARK |
| 대상 | Bluspark Global (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 1.14 |
| 유형 | 정보 노출 |
| 피해 | 2007년 이후 화물 기록·계정 정보 노출 가능 |
| 원인 | 무인증 API, 평문 비밀번호, 관리자 생성 API |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 물류 기술 업체 Bluspark Global의 화물 플랫폼 Bluvoyix가 인증 없는 API로 화물 기록과 계정 정보를 외부에 노출했습니다 [보도]. 연구자 제보에 수주간 답하지 않다가 언론 문의 뒤 고쳤습니다. 악용 흔적은 없다고 했습니다.

## 2. 공격 기법

- API 문서엔 인증이 필요하다고 적혀 있었지만, 실제로는 비밀번호 없이 민감 데이터를 돌려줬습니다. [보도] ([TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1)](https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/))
- 직원·고객 비밀번호(관리자 계정 포함)가 평문으로 저장돼 그대로 조회됐습니다. [보도] ([TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1)](https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/))
- 문서화된 API 명령으로 누구나 관리자 계정을 만들 수 있었고, 연구자는 이 계정으로 2007년 이후 고객 데이터 접근을 확인했습니다. [보도] ([TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1)](https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/))
- 세션 토큰 검증이 없었고, 고객 문의 폼의 API 호출을 바꿔 실제 고객 명의 피싱 메일을 보낼 수 있었습니다. [보도] ([TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1)](https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/))
- 2025년 10월 제보 뒤 수주간 응답이 없었고, 회사는 이후 대부분 고쳤으며 고객 피해 징후는 없다고 했습니다. [보도] ([TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1)](https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/))

## 3. 재발 방지 점검 포인트

- **API 인증 강제:** 문서와 실제 동작이 같은지 배포 전 무인증 호출 테스트로 확인합니다.
- **비밀번호 저장:** 평문 저장을 없애고 bcrypt·Argon2 같은 해시로 바꿉니다.
- **제보 창구:** 취약점 제보 채널(VDP)을 열고 접수 후 응답 기한을 정합니다.

## 참고 자료

- TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1): https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
