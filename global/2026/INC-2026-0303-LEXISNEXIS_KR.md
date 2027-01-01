# [사고 기록] LexisNexis Legal & Professional (미국)

> 한 줄 요약: 법률 정보 업체 서버 일부 침해, 2020년 이전 고객 데이터 유출. 공격자는 React2Shell 미패치 악용 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0303-LEXISNEXIS |
| 대상 | LexisNexis Legal & Professional (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.3 |
| 유형 | 정보 유출 |
| 피해 | 2020년 이전 레거시 고객 데이터 서버 일부 접근 |
| 원인 | 미패치 React2Shell 취약점 악용 주장, 회사는 경로 미확인 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 법률·분석 정보 업체 LexisNexis Legal & Professional이 3월 3일 일부 서버 무단 접근을 확인했습니다 [공식].
- 회사는 해당 서버에 주로 2020년 이전 레거시 데이터가 있었고 SSN·운전면허·금융 정보는 없었다고 밝혔습니다 [공식].
- FulcrumSec이 범행을 주장하며 레코드 390만 건, 클라우드 사용자 프로필 약 40만 건 탈취를 내세웠습니다 [주장].

## 2. 공격 기법

- 공격자는 2월 24일 패치되지 않은 React 프런트엔드 앱의 React2Shell 취약점으로 AWS 환경에 들어갔다고 주장했습니다. [주장] ([BleepingComputer, LexisNexis confirms data breach as hackers leak stolen files (2026.3)](https://www.bleepingcomputer.com/news/security/lexisnexis-confirms-data-breach-as-hackers-leak-stolen-files/))
- 회사는 "제한된 수의 서버"에 무단 접근이 있었다고만 확인했고 침투 경로와 날짜는 밝히지 않았습니다. [공식] ([BleepingComputer, LexisNexis confirms data breach as hackers leak stolen files (2026.3)](https://www.bleepingcomputer.com/news/security/lexisnexis-confirms-data-breach-as-hackers-leak-stolen-files/))
- 유출 항목은 고객 이름·사용자 ID·업무 연락처·사용 제품·설문 응답(IP 포함)·지원 티켓입니다. [공식] ([BleepingComputer, LexisNexis confirms data breach as hackers leak stolen files (2026.3)](https://www.bleepingcomputer.com/news/security/lexisnexis-confirms-data-breach-as-hackers-leak-stolen-files/))
- 공격자는 AWS Secrets Manager 비밀값 53개가 평문으로 있었고, ECS 작업 역할 하나가 모든 비밀값을 읽을 수 있었다고 주장했습니다. [주장] ([BleepingComputer, LexisNexis confirms data breach as hackers leak stolen files (2026.3)](https://www.bleepingcomputer.com/news/security/lexisnexis-confirms-data-breach-as-hackers-leak-stolen-files/))

## 3. 재발 방지 점검 포인트

- **외부 웹 프런트엔드:** React Server Components 등 공개 취약점이 나온 프레임워크는 노출 앱부터 바로 패치합니다. (추정 경로 기준)
- **클라우드 비밀값:** 작업 역할(IAM)이 필요한 비밀값만 읽게 권한을 쪼갭니다. (추정 경로 기준)
- **레거시 데이터:** 쓰지 않는 2020년 이전 데이터는 지우거나 분리 보관합니다.

## 참고 자료

- BleepingComputer, LexisNexis confirms data breach as hackers leak stolen files (2026.3.3): https://www.bleepingcomputer.com/news/security/lexisnexis-confirms-data-breach-as-hackers-leak-stolen-files/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
