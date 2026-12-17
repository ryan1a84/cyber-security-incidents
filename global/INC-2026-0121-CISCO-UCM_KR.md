# [사고 기록] Cisco Unified CM 제로데이 CVE-2026-20045 (여러 나라)

> 한 줄 요약: 음성 통신 관리 서버 무인증 원격 코드 실행 제로데이, 악용 시도 확인.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0121-CISCO-UCM |
| 대상 | Cisco Unified CM 제로데이 CVE-2026-20045 (여러 나라) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 1.21 |
| 유형 | 대량 악용 취약점 |
| 피해 | 통신 관리 서버 루트 권한 탈취 위험(피해 기관 미공개) |
| 원인 | 웹 관리 인터페이스 입력 검증 미흡(제로데이) |
| 피해 규모 | 작음 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Cisco가 1월 21일 Unified CM 등 음성 통신 제품의 웹 관리 인터페이스 원격 코드 실행 취약점(CVE-2026-20045)을 고치며 실제 악용 시도를 확인했다고 밝혔습니다 [공식]. 피해 기관은 공개되지 않았습니다.

## 2. 공격 기법

- 웹 관리 인터페이스로 들어오는 HTTP 요청의 입력 검증이 미흡해, 인증 없이 조작 요청만으로 OS 명령을 실행할 수 있습니다. [공식] ([Cisco, 보안 권고 cisco-sa-voice-rce-mORhqY4b (CVE-2026-20045) (2026.1)](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b))
- 일반 사용자 권한을 얻은 뒤 루트로 올라갈 수 있어 CVSS 8.2인데도 '치명(Critical)'으로 분류했습니다. [공식] ([Cisco, 보안 권고 cisco-sa-voice-rce-mORhqY4b (CVE-2026-20045) (2026.1)](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b))
- 대상은 Unified CM·SME·IM&P·Unity Connection·Webex Calling 전용 인스턴스이며, 우회책은 없습니다. [공식] ([Cisco, 보안 권고 cisco-sa-voice-rce-mORhqY4b (CVE-2026-20045) (2026.1)](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b))
- Cisco PSIRT는 실제 악용 시도를 확인했습니다. [공식] ([Cisco, 보안 권고 cisco-sa-voice-rce-mORhqY4b (CVE-2026-20045) (2026.1)](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b))

## 3. 재발 방지 점검 포인트

- **관리 화면 노출:** UCM 웹 관리 인터페이스를 인터넷·사용자망에서 떼고 관리망에서만 엽니다.
- **긴급 패치:** 14SU5·15SU4 또는 버전별 패치를 바로 적용합니다(12.5는 상위 버전으로 이전).
- **탐지:** Snort 규칙(65750~65752)과 웹 로그로 비정상 요청을 찾습니다.

## 참고 자료

- Cisco, 보안 권고 cisco-sa-voice-rce-mORhqY4b (CVE-2026-20045) (2026.1): https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
