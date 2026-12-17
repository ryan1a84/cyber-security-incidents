# [사고 기록] 유엔세계식량계획 WFP 가자 자가등록 앱 (팔레스타인)

> 한 줄 요약: 구호 대상 약 60만 가구 이름·신분증 번호·위치 유출. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0531-WFP-GAZA |
| 대상 | 유엔세계식량계획 WFP 가자 자가등록 앱 (팔레스타인) |
| 구분 | 해외 |
| 발생일 | 5.14 |
| 공개일 | 5.31 |
| 유형 | 정보 유출 |
| 피해 | 가자지구 약 60만 가구 이름·ID 번호·연락처 |
| 원인 | 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- WFP가 5월 31일(일) 가자 텔레그램 채널로 구호 대상 자가등록 앱(SRA) 침해를 알렸습니다 [공식]. 등록 플랫폼은 보안 보강을 위해 멈췄습니다 [공식].

## 2. 공격 기법

- 공격자는 5월 14일 시스템에 침입했다고 WFP가 밝혔습니다. [공식] ([BleepingComputer, UN World Food Programme breach affects 600,000 Gaza households (2026.06.04)](https://www.bleepingcomputer.com/news/security/un-world-food-programme-breach-affects-600-000-gaza-households/))
- 약 60만 가구의 이름·신분증 번호·전화번호·동네 단위 위치 정보가 유출됐습니다. [공식] ([BleepingComputer, UN World Food Programme breach affects 600,000 Gaza households (2026.06.04)](https://www.bleepingcomputer.com/news/security/un-world-food-programme-breach-affects-600-000-gaza-households/))
- 등록 플랫폼은 긴급 보안 조치를 위해 중단됐고, 구호 배분은 계속된다고 했습니다. [공식] ([BleepingComputer, UN World Food Programme breach affects 600,000 Gaza households (2026.06.04)](https://www.bleepingcomputer.com/news/security/un-world-food-programme-breach-affects-600-000-gaza-households/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BleepingComputer(WFP 텔레그램 공지·The New Humanitarian 인용), Privacy Guides 주간 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 인터넷에 열린 등록 앱의 인증·조회 API와 관리자 계정부터 점검합니다.
- **취약 계층 데이터:** 위치·신분 정보는 등록 목적이 끝나면 분리 보관하고 조회를 최소화합니다.

## 참고 자료

- BleepingComputer, UN World Food Programme breach affects 600,000 Gaza households (2026.06.04): https://www.bleepingcomputer.com/news/security/un-world-food-programme-breach-affects-600-000-gaza-households/
- Privacy Guides, Data Breach Roundup (May 29 - June 4, 2026) (2026.06.05): https://www.privacyguides.org/news/2026/06/05/data-breach-roundup-may-29-june-4-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
