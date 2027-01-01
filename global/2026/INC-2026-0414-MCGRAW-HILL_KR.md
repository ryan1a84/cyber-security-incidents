# [사고 기록] McGraw-Hill (미국)

> 한 줄 요약: 약 1,350만 계정 이름·연락처 유출. 세일즈포스 공개 웹페이지 설정 오류.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0414-MCGRAW-HILL |
| 대상 | McGraw-Hill (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.14 |
| 유형 | 정보 유출 |
| 피해 | 약 1,350만 계정 이름·연락처 유출 |
| 원인 | 세일즈포스 호스팅 웹페이지 설정 오류 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 교육 출판사 McGraw-Hill이 세일즈포스에 호스팅한 웹페이지 설정 오류로 데이터를 빼앗겼다고 확인했습니다 [공식]. 회사는 '제한적·비민감' 정보라고 했지만 유출 데이터는 약 1,350만 계정으로 집계됐습니다 [보도].

## 2. 공격 기법

- 자사 플랫폼의 세일즈포스 호스팅 웹페이지에서 제한된 데이터에 무단 접근이 있었고, 여러 조직에 걸친 세일즈포스 설정 오류의 일부라고 밝혔습니다. [공식] ([BleepingComputer, McGraw-Hill confirms data breach following extortion threat (2026.4.14)](https://www.bleepingcomputer.com/news/security/mcgraw-hill-confirms-data-breach-following-extortion-threat/))
- 세일즈포스 계정·고객 DB·교재·내부 시스템은 무관하고, SSN·금융계좌·학생 데이터는 없었다고 했습니다. [공식] ([BleepingComputer, McGraw-Hill confirms data breach following extortion threat (2026.4.14)](https://www.bleepingcomputer.com/news/security/mcgraw-hill-confirms-data-breach-following-extortion-threat/))
- 유출 데이터는 약 1,350만 계정의 이름·이메일·전화번호·주소로 집계됐습니다. [보도] ([Check Point Research, 20th April – Threat Intelligence Report (2026.4.20)](https://research.checkpoint.com/2026/20th-april-threat-intelligence-report/))
- ShinyHunters는 4,500만 건을 가졌다며 4월 14일 공개를 예고했습니다. [주장] ([BleepingComputer, McGraw-Hill confirms data breach following extortion threat (2026.4.14)](https://www.bleepingcomputer.com/news/security/mcgraw-hill-confirms-data-breach-following-extortion-threat/))

## 3. 재발 방지 점검 포인트

- **공개 웹페이지:** 세일즈포스 공개 사이트의 게스트 사용자 권한과 객체 공유 설정을 점검해 무인증 조회를 막습니다. (추정 경로 기준)
- **SaaS 설정 진단:** SaaS 보안 설정을 정기 진단하고, 공개 페이지에서 나가는 대량 조회를 탐지합니다.

## 참고 자료

- BleepingComputer, McGraw-Hill confirms data breach following extortion threat (2026.4.14): https://www.bleepingcomputer.com/news/security/mcgraw-hill-confirms-data-breach-following-extortion-threat/
- Check Point Research, 20th April – Threat Intelligence Report (2026.4.20): https://research.checkpoint.com/2026/20th-april-threat-intelligence-report/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
