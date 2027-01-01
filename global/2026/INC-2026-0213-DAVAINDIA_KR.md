# [사고 기록] DavaIndia Pharmacy (인도)

> 한 줄 요약: 주문 약 1.7만 건·883개 매장 관리 기능 노출. 인증 없는 관리자 API로 슈퍼관리자 계정 생성 가능.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0213-DAVAINDIA |
| 대상 | DavaIndia Pharmacy (인도) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.13 |
| 유형 | 정보 노출 |
| 피해 | 주문 약 1.7만 건·883개 매장 관리 기능 노출 |
| 원인 | 인증 없는 관리자 API로 슈퍼관리자 계정 생성 가능 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 매장 2,300곳이 넘는 인도 약국 체인 DavaIndia(Zota Healthcare) 웹사이트에 인증 없이 '슈퍼관리자' 계정을 만들 수 있는 관리자 API가 열려 있었습니다 [보도]. 보안 연구자가 찾아 신고했고, 악용 흔적은 없었습니다 [보도].

## 2. 공격 기법

- 보안이 허술한 관리자 API로 인증 없는 사용자가 높은 권한의 '슈퍼관리자' 계정을 만들 수 있었습니다. [보도] ([TechCrunch, India's major pharmacy chain exposed customer data and internal systems (2026.2)](https://techcrunch.com/2026/02/13/indias-major-pharmacy-chain-exposed-customer-data-and-internal-systems/))
- 시스템 타임스탬프로 보아 이 인터페이스는 2024년 말부터 열려 있었습니다. [보도] ([TechCrunch, India's major pharmacy chain exposed customer data and internal systems (2026.2)](https://techcrunch.com/2026/02/13/indias-major-pharmacy-chain-exposed-customer-data-and-internal-systems/))
- 온라인 주문 약 1만 7천 건의 이름·연락처·주소·결제액·구매 의약품과 883개 매장의 가격·처방 필요 여부·할인 설정이 노출됐습니다. [보도] ([TechCrunch, India's major pharmacy chain exposed customer data and internal systems (2026.2)](https://techcrunch.com/2026/02/13/indias-major-pharmacy-chain-exposed-customer-data-and-internal-systems/))
- 연구자는 2025년 8월 인도 CERT-In에 신고했고 몇 주 안에 고쳐졌으며, 2월 13일 내용을 공개했습니다. [보도] ([TechCrunch, India's major pharmacy chain exposed customer data and internal systems (2026.2)](https://techcrunch.com/2026/02/13/indias-major-pharmacy-chain-exposed-customer-data-and-internal-systems/))

## 3. 재발 방지 점검 포인트

- **관리자 API:** 관리자 기능 API는 서버에서 인증·권한을 반드시 확인하고, 계정 생성 API는 외부에서 막습니다.
- **더 일찍 잡기:** 배포 전 API 목록을 뽑아 인증 없는 관리자 경로가 있는지 자동 점검합니다.
- **피해 줄이기:** 관리자 계정 생성·권한 변경 이벤트에 즉시 알림을 겁니다.

## 참고 자료

- TechCrunch, India's major pharmacy chain exposed customer data and internal systems (2026.2): https://techcrunch.com/2026/02/13/indias-major-pharmacy-chain-exposed-customer-data-and-internal-systems/
- Privacy Guides, Data Breach Roundup (Feb 13 – Feb 19, 2026) (2026.2): https://www.privacyguides.org/posts/2026/02/20/data-breach-roundup-feb-6-feb-12-2026-2

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
