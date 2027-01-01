# [사고 기록] TrueConf 서버 취약점 악용 백도어 설치 파일 유포 (Head Mare, 러시아)

> 한 줄 요약: 패치 안 된 TrueConf 화상회의 서버를 뚫고 클라이언트 설치 파일을 백도어 버전으로 바꿔치기.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0808-TRUECONF-HEADMARE |
| 대상 | TrueConf 서버 취약점 악용 백도어 설치 파일 유포 (Head Mare, 러시아) |
| 구분 | 해외 |
| 발생일 | 2026.7 |
| 공개일 | 8.7 |
| 유형 | 공급망 |
| 피해 | 러시아 기관 다수에 백도어 심은 설치 파일 유포 |
| 원인 | 미패치 TrueConf 서버 샌드박스 탈출 취약점 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- TrueConf는 러시아 기업·정부가 Zoom·Teams 대신 쓰는 온프레미스 화상회의 제품입니다 [보도].
- 카스퍼스키는 7월 해킹 그룹 Head Mare가 고객사 TrueConf 서버를 뚫어 클라이언트 설치 파일을 바꿔치기한 공격을 찾아 8월 7일 공개했습니다 [보도].
- 계측·전자·운송·에너지·IT·SW 개발 기업이 표적이었고, 협력사 서버에 접속한 다른 회사 직원도 감염될 수 있었습니다 [보도].

## 2. 공격 기법

- TrueConf 격리 환경에서 인증 없이 스크립트를 실행하는 결함(CVE-2026-72529, KLCERT-26-057)과 샌드박스를 탈출해 OS 명령을 실행하는 결함(CVE-2026-72530, KLCERT-26-058)이 쓰였습니다. 6월 18일 5.3.9·5.4.9·5.5.5에서 고쳤지만 적용 안 된 서버가 당했습니다. [보도] ([Kaspersky ICS CERT, TrueConf Server missing authentication for critical function (2026.8.7)](https://ics-cert.kaspersky.com/advisories/2026/08/11/trueconf-server-missing-authentication-for-critical-function/), [Kaspersky ICS CERT, TrueConf Server breakout from isolated environment (2026.8.7)](https://ics-cert.kaspersky.com/vulnerabilities/trueconf-server-breakout-from-isolated-environment/))
- 공격자는 웹셸로 TrueConf DB에 접근한 뒤 서버에 올라 있는 정상 설치 파일을 PhantomCore 백도어가 든 버전으로 바꿨습니다. [보도] ([BleepingComputer, TrueConf 서버 침해해 설치 파일 트로이목마화 (2026.8)](https://bleepingcomputer.com/news/security/hackers-breach-trueconf-to-trojanize-client-installers-with-backdoors))
- 사용자는 디지털 서명 없는 설치 파일을 업데이트로 받아 실행했고, OneDrive로 명령을 받는 PhantomGraph가 LSASS 메모리를 덤프해 자격증명을 훔쳤습니다. [보도] ([BleepingComputer, TrueConf 서버 침해해 설치 파일 트로이목마화 (2026.8)](https://bleepingcomputer.com/news/security/hackers-breach-trueconf-to-trojanize-client-installers-with-backdoors))

## 3. 재발 방지 점검 포인트

- **온프레미스 협업 서버:** 화상회의·메신저 서버는 보안 패치를 공개 즉시 적용합니다.
- **더 일찍 잡기:** 서버가 배포하는 클라이언트 설치 파일의 해시·서명을 주기적으로 대조하고, 서명 없는 업데이트는 실행을 막습니다.
- **피해 줄이기:** 협력사 서버에서 받은 설치 파일도 사내 배포 경로를 거쳐서만 설치하게 합니다.

## 참고 자료

- BleepingComputer, Hackers breach TrueConf to trojanize client installers with backdoors (2026.8.8): https://bleepingcomputer.com/news/security/hackers-breach-trueconf-to-trojanize-client-installers-with-backdoors
- Kaspersky ICS CERT, TrueConf Server missing authentication for critical function (2026.8.7): https://ics-cert.kaspersky.com/advisories/2026/08/11/trueconf-server-missing-authentication-for-critical-function/
- Kaspersky ICS CERT, TrueConf Server breakout from isolated environment (2026.8.7): https://ics-cert.kaspersky.com/vulnerabilities/trueconf-server-breakout-from-isolated-environment/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
