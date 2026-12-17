# [사고 기록] BigCommerce 입점몰 (Ribon 앱 경유, 미국)

> 한 줄 요약: 커머스 SaaS의 서드파티 앱 자격증명이 털려 여러 입점몰 고객 정보 유출과 스크립트 삽입. 플랫폼 본체는 무사.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0917-BIGCOMMERCE-RIBON |
| 대상 | BigCommerce 입점몰 (Ribon 앱 경유, 미국) |
| 구분 | 해외 |
| 발생일 | 9.13 |
| 공개일 | 9.17 |
| 유형 | 공급망 |
| 피해 | 입점몰 고객 정보 유출, 일부 몰에 악성 스크립트 삽입 |
| 원인 | 서드파티 앱 Ribon 자격증명·앱 키 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- BigCommerce는 미국 이커머스 SaaS입니다. 9월 17일 입점몰용 서드파티 앱 Ribon·Ribon 1.5의 자격증명 탈취를 확인하고 앱을 내렸습니다 [공식]. 영국 Master of Malt 등 여러 입점몰이 고객 정보 유출을 알렸습니다 [보도].

## 2. 공격 기법

- 공격자는 Ribon·Ribon 1.5 앱(Fastr 계열 운영) 자격증명을 탈취해 일부 입점몰 페이지에 악성 스크립트를 넣었습니다. [공식] ([BleepingComputer, BigCommerce alerts merchants of data breach linked to Ribon apps (2026.9)](https://www.bleepingcomputer.com/news/security/bigcommerce-alerts-merchants-of-data-breach-linked-to-ribon-apps/))
- 탈취한 앱 키로 9월 13~17일 BigCommerce 환경의 기존 고객 레코드에도 접근했습니다. [보도] ([BleepingComputer, BigCommerce alerts merchants of data breach linked to Ribon apps (2026.9)](https://www.bleepingcomputer.com/news/security/bigcommerce-alerts-merchants-of-data-breach-linked-to-ribon-apps/))
- BigCommerce는 앱을 즉시 제거하고 피해 몰에 직접 알렸으며, 자사 플랫폼은 뚫리지 않았고 비밀번호·카드 정보는 따로 저장돼 유출되지 않았다고 했습니다. [공식] ([BleepingComputer, BigCommerce alerts merchants of data breach linked to Ribon apps (2026.9)](https://www.bleepingcomputer.com/news/security/bigcommerce-alerts-merchants-of-data-breach-linked-to-ribon-apps/))
- Master of Malt는 이름·이메일·전화·배송지가 유출됐고 수백 개 몰로 번질 수 있다며 영국 ICO에 신고했습니다. [보도] ([BleepingComputer, BigCommerce alerts merchants of data breach linked to Ribon apps (2026.9)](https://www.bleepingcomputer.com/news/security/bigcommerce-alerts-merchants-of-data-breach-linked-to-ribon-apps/))

## 3. 재발 방지 점검 포인트

- **서드파티 앱 권한:** 입점몰 앱이 고객 레코드 전체 읽기·스크립트 삽입 권한까지 가져야 하는지 줄입니다.
- **앱 키 이상 사용:** 앱 키로 고객 데이터를 대량 조회하면 플랫폼 쪽에서 막고 몰에 알립니다.
- **상점 스크립트:** 상점 페이지에 새 스크립트가 붙으면 변경 알림과 CSP로 잡습니다.

## 참고 자료

- BleepingComputer, BigCommerce alerts merchants of data breach linked to Ribon apps (2026.9.21): https://www.bleepingcomputer.com/news/security/bigcommerce-alerts-merchants-of-data-breach-linked-to-ribon-apps/
- Privacy Guides, Data Breach Roundup (Sep 18 - 24, 2026) (2026.9.25): https://www.privacyguides.org/news/2026/09/25/data-breach-roundup-sep-18-24-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
