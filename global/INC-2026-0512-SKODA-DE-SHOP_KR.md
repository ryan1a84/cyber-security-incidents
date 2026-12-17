# [사고 기록] 슈코다 독일 수입사 온라인숍 (독일)

> 한 줄 요약: 고객 연락처·주문·비밀번호 해시 유출, 규모 미공개. 쇼핑몰 소프트웨어 취약점.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0512-SKODA-DE-SHOP |
| 대상 | 슈코다 독일 수입사 온라인숍 (독일) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 5.12 |
| 유형 | 정보 유출 |
| 피해 | 고객 이름·주소·연락처·주문 정보·비밀번호 해시 |
| 원인 | 쇼핑몰 표준 소프트웨어 취약점 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 슈코다가 5월 12일 독일 수입사가 운영하는 굿즈 온라인숍(shop.skoda-auto.de) 해킹을 공지했습니다 [공식]. 슈코다 커넥트 포털 등 다른 시스템은 영향이 없다고 했습니다 [공식].

## 2. 공격 기법

- 공격자는 온라인숍에 쓰인 표준 소프트웨어의 취약점을 악용했고, 취약점은 이후 고쳤다고 했습니다. [공식] ([BleepingComputer, Skoda warns of customer data breach after online shop hack (2026.05.12)](https://www.bleepingcomputer.com/news/security/skoda-warns-of-customer-data-breach-after-online-shop-hack/))
- 어떤 제품·취약점인지는 밝히지 않았습니다. [보도] ([BleepingComputer, Skoda warns of customer data breach after online shop hack (2026.05.12)](https://www.bleepingcomputer.com/news/security/skoda-warns-of-customer-data-breach-after-online-shop-hack/))
- 유출 항목은 이름·주소·이메일·전화번호·주문 정보와 로그인 이메일·비밀번호 해시입니다. [공식] ([BleepingComputer, Skoda warns of customer data breach after online shop hack (2026.05.12)](https://www.bleepingcomputer.com/news/security/skoda-warns-of-customer-data-breach-after-online-shop-hack/))
- 카드 정보 전체는 쇼핑몰에 저장하지 않아 빠졌다고 했습니다. [공식] ([BleepingComputer, Skoda warns of customer data breach after online shop hack (2026.05.12)](https://www.bleepingcomputer.com/news/security/skoda-warns-of-customer-data-breach-after-online-shop-hack/))

## 3. 재발 방지 점검 포인트

- **상용 쇼핑몰 솔루션:** 수입사·대리점이 운영하는 몰도 본사 기준으로 패치 현황을 받아 봅니다.
- **비밀번호 해시 유출 대비:** 강한 해시(bcrypt·Argon2)를 쓰고, 유출 시 전 고객 비밀번호를 초기화합니다.

## 참고 자료

- BleepingComputer, Skoda warns of customer data breach after online shop hack (2026.05.12): https://www.bleepingcomputer.com/news/security/skoda-warns-of-customer-data-breach-after-online-shop-hack/
- Privacy Guides, Data Breach Roundup (May 8 - 14, 2026) (2026.05.16): https://www.privacyguides.org/news/2026/05/16/data-breach-roundup-may-8-14-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
