# [사고 기록] Vanderbilt University (미국)

> 한 줄 요약: 캠퍼스 시스템 제한, 단계적 복구(수주 예상). 미공개(BYOD 그룹이 암호화·유출 주장).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1109-VANDERBILT-UNIV |
| 대상 | Vanderbilt University (미국) |
| 구분 | 해외 |
| 발생일 | 11.9 전후 |
| 공개일 | 11.9 |
| 유형 | 랜섬웨어 |
| 피해 | 캠퍼스 시스템 제한, 단계적 복구(수주 예상) |
| 원인 | 미공개(BYOD 그룹이 암호화·유출 주장) |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 밴더빌트대가 11월 9일 사이버 보안 사고를 알리고 시스템을 제한한 뒤 단계적으로 복구하고 있습니다 [공식]. 완전 복구에 몇 주가 걸릴 수 있다고 했습니다.
- BYOD 랜섬웨어 그룹은 DB 암호화와 SSN 100만 건 이상 탈취를 주장하지만, 대학은 확인하지 않았습니다 [주장].

## 2. 공격 기법

- Wi-Fi, Okta(MFA 유지), Outlook, Brightspace, Zoom 등은 먼저 복구했고 다른 시스템은 제한했습니다. [공식] ([Malwarebytes, Vanderbilt restores systems after cyberattack as hackers claim data theft (2026.11)](https://www.malwarebytes.com/blog/news/2026/11/vanderbilt-restores-systems-after-cyberattack-as-hackers-claim-data-theft))
- BYOD 그룹은 도메인 컨트롤러 장악과 백업 확보를 주장했습니다. [주장] ([Malwarebytes, Vanderbilt restores systems after cyberattack as hackers claim data theft (2026.11)](https://www.malwarebytes.com/blog/news/2026/11/vanderbilt-restores-systems-after-cyberattack-as-hackers-claim-data-theft))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: Malwarebytes, 보안 매체 검색. [보도] ([Malwarebytes, Vanderbilt restores systems after cyberattack as hackers claim data theft (2026.11)](https://www.malwarebytes.com/blog/news/2026/11/vanderbilt-restores-systems-after-cyberattack-as-hackers-claim-data-theft))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 노출 원격 접속 장비와 관리자 계정부터 점검합니다.
- **백업:** 도메인 컨트롤러 장악에도 지워지지 않는 오프라인 백업을 따로 둡니다.

## 참고 자료

- Malwarebytes, Vanderbilt restores systems after cyberattack as hackers claim data theft (2026.11.11): https://www.malwarebytes.com/blog/news/2026/11/vanderbilt-restores-systems-after-cyberattack-as-hackers-claim-data-theft

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
