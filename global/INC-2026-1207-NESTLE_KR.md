# [사고 기록] Nestlé (식품, 스위스)

> 한 줄 요약: 임직원·협력사 디렉터리, 이메일 주소 100만 개 이상. 불법 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1207-NESTLE |
| 대상 | Nestlé (식품, 스위스) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.7 |
| 유형 | 정보 유출 |
| 피해 | 임직원·협력사 디렉터리, 이메일 주소 100만 개 이상 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- Nestlé가 12월 7일 사이버 공격 가능성을 조사 중이라고 밝힌 뒤 12월 10일 임직원·소비자·협력사 데이터 무단 접근을 확인했습니다 [공식].
- 갈취 조직 두 곳이 같은 데이터로 보이는 임직원 디렉터리 기록을 각각 올렸습니다 [주장].
- 후속(12.22): 유출된 직원·협력사 디렉터리에서 이메일 주소 100만 개 이상이 확인됐습니다. 이름·전화번호·직함도 들어 있습니다 [보도].

## 2. 공격 기법

- 12월 10일 해커가 일부 데이터에 무단 접근했다고 확인했고, 임직원·일부 소비자·협력사 데이터가 포함됐습니다. 인원과 항목은 밝히지 않았고 영업엔 영향이 없다고 했습니다. [공식] ([SecurityWeek, Nestle Confirms Hackers Accessed Employee and Consumer Data (2026.12)](https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/))
- Emperador는 51GB·약 98.8만 건을 주장하며 8천만 달러를 요구했고, The Cabal은 Azure AD/Entra 디렉터리에서 98.7만 건을 가져갔다고 주장했습니다. [주장] ([SecurityWeek, Nestle Confirms Hackers Accessed Employee and Consumer Data (2026.12)](https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/))
- 두 조직 샘플에서 같은 레코드가 나와 출처가 같다는 분석이 있습니다. [보도] ([SecurityWeek, Nestle Confirms Hackers Accessed Employee and Consumer Data (2026.12)](https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: SecurityWeek, Privacy Guides 주간 정리. [보도] ([SecurityWeek, Nestle Confirms Hackers Accessed Employee and Consumer Data (2026.12)](https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** Entra ID 디렉터리 대량 조회·내보내기 권한을 가진 계정과 등록 앱부터 점검합니다.
- **디렉터리 유출 대비:** 임직원 디렉터리가 나간 것을 전제로 사칭 피싱 경고와 관리자 계정 MFA 재확인을 합니다.

## 참고 자료

- SecurityWeek, Nestle Confirms Hackers Accessed Employee and Consumer Data (2026.12.10): https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/
- Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12.11): https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026
- SecurityWeek, 1 Million Email Addresses Exposed in Nestle Data Breach (2026.12.22): https://www.securityweek.com/1-million-email-addresses-exposed-in-nestle-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
