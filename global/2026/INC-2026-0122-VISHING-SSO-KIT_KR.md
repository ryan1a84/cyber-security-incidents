# [사고 기록] 보이스피싱 연동 SSO 피싱 키트 캠페인 (여러 나라)

> 한 줄 요약: 통화와 실시간 연동하는 피싱 키트로 Okta·Google·MS 계정 MFA 우회.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0122-VISHING-SSO-KIT |
| 대상 | 보이스피싱 연동 SSO 피싱 키트 캠페인 (여러 나라) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 1.22 |
| 유형 | 계정 탈취 캠페인 |
| 피해 | SSO 계정 탈취·MFA 우회(피해 규모 미공개) |
| 원인 | 보이스피싱으로 MFA 승인·OTP 입력 유도 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Okta가 1월 22일 보이스피싱 통화에 맞춰 화면을 실시간으로 바꾸는 피싱 키트가 서비스형으로 팔리며 Okta·Google·Microsoft·암호화폐 서비스 계정을 노린다고 경보를 냈습니다 [공식].

## 2. 공격 기법

- 공격자는 대상을 조사한 뒤 회사·지원센터 번호를 사칭해 IT·보안 담당자인 척 전화합니다. [공식] ([Okta Threat Intelligence, 보이스피싱 통화에 맞춰 움직이는 피싱 키트 분석 (2026.1)](https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/))
- 피해자가 입력한 ID·비밀번호를 실제 로그인 페이지에 바로 넣어 어떤 MFA가 뜨는지 보고, 같은 화면을 피해자 브라우저에 띄워 푸시 승인·OTP 입력을 유도합니다. [공식] ([Okta Threat Intelligence, 보이스피싱 통화에 맞춰 움직이는 피싱 키트 분석 (2026.1)](https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/))
- 숫자 맞추기(number matching) 푸시도 통화 중 숫자를 물어보면 뚫립니다. [공식] ([Okta Threat Intelligence, 보이스피싱 통화에 맞춰 움직이는 피싱 키트 분석 (2026.1)](https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/))
- 키트는 서비스형으로 팔려 여러 침투 조직이 쓰고 있습니다. [공식] ([Okta Threat Intelligence, 보이스피싱 통화에 맞춰 움직이는 피싱 키트 분석 (2026.1)](https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/))

## 3. 재발 방지 점검 포인트

- **피싱 방지형 MFA:** 관리자·직원 SSO에 FIDO2 패스키나 기기 바인딩 인증을 우선 적용합니다.
- **접속 위치 제한:** 익명화 서비스 경유 로그인을 막고 사내망을 허용 목록으로 둡니다.
- **전화 인증 원칙:** 헬프데스크가 먼저 전화해 MFA 승인을 요구하지 않는다는 원칙을 공지합니다.

## 참고 자료

- Okta Threat Intelligence, 보이스피싱 통화에 맞춰 움직이는 피싱 키트 분석 (2026.1): https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
