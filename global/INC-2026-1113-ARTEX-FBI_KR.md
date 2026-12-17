# [사고 기록] ARTEX AI 침투 캠페인 (여러 나라)

> 한 줄 요약: 각국 정부·금융·기반시설, 일부 3시간 안에 관리자 권한. 패스워드 스프레이·노출 자격증명·설정 오류 연쇄.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1113-ARTEX-FBI |
| 대상 | ARTEX AI 침투 캠페인 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 2026.10~ (FBI 기준) |
| 공개일 | 11.13 |
| 유형 | 침해 캠페인 |
| 피해 | 각국 정부·금융·기반시설, 일부 3시간 안에 관리자 권한 |
| 원인 | 패스워드 스프레이·노출 자격증명·설정 오류 연쇄 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- FBI가 11월 13일(금) FLASH 경보로 ARTEX 기반 공격을 알렸고, 12월 5일 공익 경보(PSA)를 추가로 냈습니다 [공식].
- 2026년 10월부터 정부·법집행·금융·기술·국방·의료 등 각국 조직을 노렸고, 일부는 첫 공격부터 관리자 권한까지 3시간이 안 걸렸습니다 [보도].
- ConnectWise Cloud Backup 공급망 공격과 한국 은행 공격이 사례로 꼽혔습니다. 한국 피해는 국내 기록에 따로 둡니다 [보도].

## 2. 공격 기법

- 프록시 인프라를 거친 패스워드 스프레이와 자격증명 검증을 썼습니다. [공식] ([FBI IC3, Public Service Announcement I-120526-PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- 새로 찾았거나 노출된 자격증명을 쓰고, Playwright로 ADFS·Azure AD·Exchange 로그인을 시험했습니다. [공식] ([FBI IC3, Public Service Announcement I-120526-PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- 인증서 투명성 기록으로 API·서브도메인을 찾고, 작은 설정 오류를 이어 관리자 권한을 얻었습니다. [공식] ([FBI IC3, Public Service Announcement I-120526-PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- 서비스 계정·API 토큰 같은 비인간 계정을 가로채고 클라우드 앱 권한을 악용했습니다. [공식] ([FBI IC3, Public Service Announcement I-120526-PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- 파트너 포털·직원용 앱·레거시 서비스·외부 연동처럼 덜 챙기는 시스템을 노렸습니다. [보도] ([BleepingComputer, FBI warns ARTEX AI hacking tool is powering global cyberattacks (2026.11.15)](https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/))
- User-Agent에 "artex-auth-pentest" 같은 흔적이 남을 수 있지만 정찰 뒤 바꿀 수 있습니다. [공식] ([BleepingComputer, FBI urges automated defenses against AI-powered cyberattacks (2026.12.6)](https://bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks))

## 3. 재발 방지 점검 포인트

- **로그인 노출:** 관리자 화면과 ADFS·Exchange 로그인을 외부에서 줄이고 패스워드 스프레이 탐지를 둡니다.
- **비인간 계정:** 서비스 계정·앱 비밀을 짧은 수명 토큰으로 바꾸고 서비스 주체 로그인을 감시합니다.
- **자동 차단:** 자격증명 폐기·시스템 격리를 자동화해 사람보다 빠른 공격에 맞춥니다.

## 참고 자료

- BleepingComputer, FBI warns ARTEX AI hacking tool is powering global cyberattacks (2026.11.15): https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/
- FBI IC3, Public Service Announcement I-120526-PSA (2026.12.5): https://www.ic3.gov/PSA/2026/PSA261205
- BleepingComputer, FBI urges automated defenses against AI-powered cyberattacks (2026.12.6): https://bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
