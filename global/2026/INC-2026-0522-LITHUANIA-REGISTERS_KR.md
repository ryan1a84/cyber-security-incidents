# [사고 기록] 리투아니아 국가등기센터 (리투아니아)

> 한 줄 요약: 국가 등기 60만 건 이상 유출. 열람 권한 기관의 로그인 정보 악용, 외국 정부 배후 지목.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0522-LITHUANIA-REGISTERS |
| 대상 | 리투아니아 국가등기센터 (리투아니아) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 5.22 |
| 유형 | 정보 유출 |
| 피해 | 부동산·법인 등기 60만 건 이상 유출 |
| 원인 | 열람 권한 기관 계정으로 대량 조회 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 리투아니아 검찰이 5월 22일 국가 등기 데이터 대량 유출을 발표하고 외국 정부 소행으로 봤습니다 [공식]. 국가등기센터장이 사임했습니다 [보도].

## 2. 공격 기법

- 데이터를 받을 권한이 있는 기관의 로그인 정보로 60만 건 넘는 등기 정보를 빼냈습니다. [공식] ([Euronews, Lithuania warns mass data leak was work of foreign country (2026.05.25)](https://www.euronews.com/2026/05/25/lithuania-warns-mass-data-leak-was-work-of-foreign-country))
- 유출은 주로 부동산·법인 등기였습니다. [공식] ([Euronews, Lithuania warns mass data leak was work of foreign country (2026.05.25)](https://www.euronews.com/2026/05/25/lithuania-warns-mass-data-leak-was-work-of-foreign-country))
- 당국은 의심 계정을 막고 남은 이용 기관에 새 자격증명을 요구했습니다. [공식] ([Euronews, Lithuania warns mass data leak was work of foreign country (2026.05.25)](https://www.euronews.com/2026/05/25/lithuania-warns-mass-data-leak-was-work-of-foreign-country))
- 야당 의원은 정보요원·군인·외교관 주소가 노출됐을 수 있다고 경고했지만 확인된 사실은 아닙니다. [보도] ([Euronews, Lithuania warns mass data leak was work of foreign country (2026.05.25)](https://www.euronews.com/2026/05/25/lithuania-warns-mass-data-leak-was-work-of-foreign-country))

## 3. 재발 방지 점검 포인트

- **외부 기관 조회 계정:** 기관별 조회 목적·건수 한도를 두고, 공용 계정 대신 개인 단위 인증을 씁니다.
- **대량 조회 탐지:** 평소와 다른 시간·양의 조회를 실시간으로 막습니다.

## 참고 자료

- Euronews, Lithuania warns mass data leak was work of foreign country (2026.05.25): https://www.euronews.com/2026/05/25/lithuania-warns-mass-data-leak-was-work-of-foreign-country
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
