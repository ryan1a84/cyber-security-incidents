# [사고 기록] Deloitte US (급여 데이터, 미국)

> 한 줄 요약: 미국 직원 등 약 39만 명 급여 기록, SSN·계좌·법인카드 번호. 불법 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1210-DELOITTE-US-PAYROLL |
| 대상 | Deloitte US (급여 데이터, 미국) |
| 구분 | 해외 |
| 발생일 | 9.21 확인 |
| 공개일 | 12.10 |
| 유형 | 정보 유출 |
| 피해 | 미국 직원 등 약 39만 명 급여 기록, SSN·계좌·법인카드 번호 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- Deloitte US가 12월 10일 미국 직원들에게 급여 데이터 유출을 통지했습니다 [공식].
- 고객 데이터·시스템은 영향이 없다고 했고 피해 인원은 밝히지 않았습니다 [공식].
- 후속(12.18): 신고 자료 기준 피해 인원은 약 39만 명입니다 [보도].

## 2. 공격 기법

- 9월 21일 사고를 확인했고 11월 12일 데이터 유출 가능성을 판단해 12월 10일 통지 메일을 보냈습니다. 12월 11일 캘리포니아주 법무장관에 통지문 샘플을 냈습니다. [공식] ([SecurityWeek, Deloitte Notifies US Employees of Payroll Data Breach (2026.12)](https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/))
- 급여 관련 내부 데이터에 무단 접근이 있었고 이름·SSN·생년월일·금융 계좌·라우팅 번호·법인카드 번호(유효기간·CVC 제외)·보수 정보가 포함될 수 있습니다. [공식] ([SecurityWeek, Deloitte Notifies US Employees of Payroll Data Breach (2026.12)](https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/))
- The Gentlemen 랜섬웨어 조직이 10월 Deloitte 해킹을 주장했지만 이번 건과의 관련성은 불분명합니다. [보도] ([SecurityWeek, Deloitte Notifies US Employees of Payroll Data Breach (2026.12)](https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: SecurityWeek(Bloomberg·캘리포니아 법무장관 통지문 인용). [보도] ([SecurityWeek, Deloitte Notifies US Employees of Payroll Data Breach (2026.12)](https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 급여·HR 데이터에 접근할 수 있는 계정과 연동 경로부터 점검합니다.
- **통지 지연:** 발견부터 통지까지 80일 걸렸습니다. SSN·계좌가 든 데이터는 영향 판단 기한을 짧게 정해 둡니다.

## 참고 자료

- SecurityWeek, Deloitte Notifies US Employees of Payroll Data Breach (2026.12.14): https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/
- SecurityWeek, In Other News: Deloitte Breach Affects 390k, Google's Gemini Titanium, Record Crypto Theft (2026.12.18): https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
