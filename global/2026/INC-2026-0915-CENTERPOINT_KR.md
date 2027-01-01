# [사고 기록] CenterPoint Energy (미국)

> 한 줄 요약: 미국 전력·가스 회사 고객 정보 탈취를 8-K로 확인. 공격자는 공개 API에서 749만 건을 긁었다고 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0915-CENTERPOINT |
| 대상 | CenterPoint Energy (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 9.15 |
| 유형 | 정보 유출 |
| 피해 | 고객 일부 개인정보 탈취(주장 749만 건) |
| 원인 | 외부 노출 시스템 침해, 공개 API 대량 조회 주장 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- CenterPoint Energy는 텍사스·인디애나 등에서 약 700만 고객에게 전기·가스를 공급합니다. 회사는 SEC 8-K에서 외부에 노출된 시스템을 통해 일부 고객 개인정보가 빠져나갔다고 확인했고 [공식], 공격자는 749만 건을 주장하며 데이터를 풀었습니다 [주장]. 전기·가스 공급엔 영향이 없었습니다 [공식].

## 2. 공격 기법

- 회사는 SEC 8-K에서 제3자가 외부 노출 시스템을 통해 일부 고객 개인정보를 가져갔다고 밝혔습니다. [공식] ([BleepingComputer, CenterPoint Energy confirms customer data stolen in cyberattack (2026.9)](https://www.bleepingcomputer.com/news/security/centerpoint-energy-confirms-customer-data-stolen-in-cyberattack/))
- 공격자는 호출 제한·WAF 같은 자동화 차단이 없는 공개 API에서 수백만 개 ID를 차례로 넣어 데이터를 모았다고 주장했습니다. [주장] ([BleepingComputer, CenterPoint Energy confirms customer data stolen in cyberattack (2026.9)](https://www.bleepingcomputer.com/news/security/centerpoint-energy-confirms-customer-data-stolen-in-cyberattack/))
- 공격자가 주장한 항목은 이름·전화번호·주소·계좌번호·청구액·SSN 일부이고, 회사는 건수와 항목을 밝히지 않았습니다. [주장] ([Privacy Guides, Data Breach Roundup (Sep 11 - 17, 2026) (2026.9)](https://www.privacyguides.org/news/2026/09/18/data-breach-roundup-sep-11-17-2026/))
- 집단소송 소장에는 침해 기간이 8월 17일~9월 1일로 적혀 있습니다. [보도] ([BleepingComputer, CenterPoint Energy confirms customer data stolen in cyberattack (2026.9)](https://www.bleepingcomputer.com/news/security/centerpoint-energy-confirms-customer-data-stolen-in-cyberattack/))

## 3. 재발 방지 점검 포인트

- **고객 조회 API:** 요청한 사용자 본인 데이터만 돌려주는지 객체 단위 권한(BOLA)을 점검합니다. (추정 경로 기준)
- **호출 제한:** 한 출처에서 순차 ID 조회가 몰리면 차단하고 경보를 띄웁니다. (추정 경로 기준)

## 참고 자료

- BleepingComputer, CenterPoint Energy confirms customer data stolen in cyberattack (2026.9.15): https://www.bleepingcomputer.com/news/security/centerpoint-energy-confirms-customer-data-stolen-in-cyberattack/
- Privacy Guides, Data Breach Roundup (Sep 11 - 17, 2026) (2026.9.18): https://www.privacyguides.org/news/2026/09/18/data-breach-roundup-sep-11-17-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
