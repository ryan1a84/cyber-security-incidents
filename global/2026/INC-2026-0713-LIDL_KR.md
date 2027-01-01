# [사고 기록] 리들 (Lidl, 독일)

> 한 줄 요약: 독일·벨기에·네덜란드 온라인몰 고객 정보. IT 위탁사가 보관하던 파일이 새어 나감.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0713-LIDL |
| 대상 | 리들 (Lidl, 독일) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.13 |
| 유형 | 정보 유출 |
| 피해 | 독·벨·네 온라인몰 고객 이름·생년월일·전화 유출 |
| 원인 | IT 위탁사 침해로 별도 보관 고객 파일 유출 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 독일 유통사 리들이 독일·벨기에·네덜란드 온라인몰 고객에게 개인정보 유출을 메일로 알렸습니다 [공식]. 피해 인원은 밝히지 않았습니다.
- 온라인몰 시스템이 아니라 IT 위탁사가 따로 보관하던 고객 파일이 털렸습니다. 위탁사는 경찰에 신고했습니다.
- 회사 통지 메일은 7월 13일 첫 보도 전 주에 나갔습니다. 정확한 날짜는 확인하지 못해 첫 보도일을 공개일로 적었습니다.

## 2. 공격 기법

- 신원 미상의 공격자가 위탁사에 별도로 보관된 고객 데이터 파일에 잠시 접근해 일부를 가져갔습니다. [공식] ([BleepingComputer, Lidl discloses online shop breach after service provider hack (2026.07)](https://bleepingcomputer.com/news/security/lidl-discloses-online-shop-breach-after-service-provider-hack))
- 온라인몰 시스템 자체는 영향이 없었다고 밝혔습니다. [공식] ([BleepingComputer, Lidl discloses online shop breach after service provider hack (2026.07)](https://bleepingcomputer.com/news/security/lidl-discloses-online-shop-breach-after-service-provider-hack))
- 유출 항목은 호칭·이름·전화번호·이메일·생년월일·고객번호이고, 비밀번호·주소·결제 정보는 빠졌습니다. [공식] ([BleepingComputer, Lidl discloses online shop breach after service provider hack (2026.07)](https://bleepingcomputer.com/news/security/lidl-discloses-online-shop-breach-after-service-provider-hack))
- 위탁사 이름과 침투 방법은 공개되지 않았습니다. [보도] ([Privacy Guides, Data Breach Roundup (July 10 - 16, 2026) (2026.07)](https://privacyguides.org/news/2026/07/17/data-breach-roundup-july-10-16-2026))

## 3. 재발 방지 점검 포인트

- **위탁사 사본:** 위탁사가 업무용으로 받아 간 고객 데이터 사본 목록과 보관 기한을 계약서에 넣고 점검합니다.
- **파일 반출:** 위탁사 쪽 고객 파일 접근도 로그를 받아 이상 접근을 함께 봅니다.

## 참고 자료

- BleepingComputer, Lidl 온라인몰 위탁사 침해 공개 (2026.7.13): https://bleepingcomputer.com/news/security/lidl-discloses-online-shop-breach-after-service-provider-hack
- Privacy Guides, Data Breach Roundup July 10-16 (2026.7.17): https://privacyguides.org/news/2026/07/17/data-breach-roundup-july-10-16-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
