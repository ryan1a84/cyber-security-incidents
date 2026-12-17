# [사고 기록] NHN두레이

> 한 줄 요약: 미공개. 인증코드 무제한 입력, API 키 노출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1112-NHN-DOORAY |
| 대상 | NHN두레이 |
| 구분 | 국내 |
| 발생일 | 11.12 |
| 공개일 | 11.12 |
| 유형 | 계정·키 |
| 피해 | 미공개 |
| 원인 | 인증코드 무제한 입력, API 키 노출 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 이번 기간에 수법이 가장 구체적으로 공개된 사고입니다.
- 계정 탈취: '비밀번호 찾기'에서 인증코드를 반복 입력해 검증을 통과한 뒤 비밀번호를 바꾸고 로그인했습니다 [공식]. 인증코드 시도 횟수 제한이 없었던 것으로 보입니다 [추정].
- API 키 노출: 별도로 Open API의 취약점으로 일부 API 키가 노출돼 그 키로 API를 호출했습니다 [공식].
- 11월 12일 밤: 공격
- 11월 13일 새벽: 탐지해 API를 중단하고 전체 키를 폐기했습니다 [공식].

### 연쇄 피해·후속 공지

- 11.16: 두레이 고객사 오스템임플란트도 본사·자회사·해외 법인 계정 4,125개의 임직원 정보가 유출됐다고 사내 공지했습니다(전자신문 보도). [보도]

## 2. 공격 기법

- 공지 기준 사고 시간대는 11월 12일 22시경부터 13일 새벽까지입니다. [공식] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17, 두레이 공지 인용)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))
- 13일 서비스 API와 Admin API 키를 모두 폐기하고 두 API를 중단했습니다. [공식] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17, 두레이 공지 인용)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))
- 16일 23시 10분 이후 API를 재개했고, 기존 키는 모두 만료돼 재발급이 필요합니다. [공식] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17, 두레이 공지 인용)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))
- 일부 고객사의 프로젝트·드라이브·메신저·캘린더 업무 데이터가 유출됐을 수 있습니다. [공식] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17, 두레이 공지 인용)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))
- NHN두레이 자체 사내 파일에 담긴 개인정보도 유출 가능성이 있다고 밝혔습니다. [공식] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17, 두레이 공지 인용)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))
- 인증코드 허용 횟수, Open API 취약점의 성격, 노출 키 수는 공개되지 않았습니다. [보도] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))

## 3. 재발 방지 점검 포인트

- **비밀번호 찾기:** 인증코드 입력 횟수를 제한하고 초과 시 코드를 폐기합니다. (추정 경로 기준)
- **오픈 API 키:** 서비스 키와 Admin 키의 권한을 나누고 호출량을 감시합니다.
- **재설정 후 로그인:** 비밀번호 재설정 직후 새 기기 로그인을 탐지합니다.

## 참고 자료

- Rescana, NHN Dooray account takeover & API key leak (2026.11.17, 두레이 공지 인용): https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
