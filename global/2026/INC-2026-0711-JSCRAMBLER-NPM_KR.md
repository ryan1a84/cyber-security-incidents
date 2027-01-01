# [사고 기록] Jscrambler npm 패키지 (보안 업체 배포 패키지, 여러 나라)

> 한 줄 요약: 개발자 PC 침해로 npm 배포 토큰이 털려 정보탈취 악성 버전 5개 배포. 관련 패키지 포함 1,614회 내려받힘.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0711-JSCRAMBLER-NPM |
| 대상 | Jscrambler npm 패키지 (보안 업체 배포 패키지, 여러 나라) |
| 구분 | 해외 |
| 발생일 | 7.11 |
| 공개일 | 7.11 |
| 유형 | 공급망 |
| 피해 | 악성 버전 5개 배포, 관련 패키지 포함 1,614회 다운로드 |
| 원인 | 개발자 PC 침해로 npm 배포 토큰 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- JavaScript 보호 솔루션 업체 Jscrambler가 7월 11일(토) 자사 npm 패키지에 악성 버전이 무단 배포됐다고 알렸습니다 [공식].
- 초기 보도는 악성 버전이 약 2시간 동안 1,479회 내려받혔다고 했고, 회사의 7월 16일 사후 보고는 관련 패키지를 모두 합쳐 1,614회로 집계했습니다 [공식]. 정상 패키지 주간 다운로드는 약 1만 7천 회입니다 [보도].
- 내려받은 개발 환경에서 키·자격증명이 털렸을 수 있어 피해 규모를 큼(사용자 PC 악성코드)으로 분류했습니다.

## 2. 공격 기법

- 개발자 PC가 침해돼 GitHub SSH 키와 npm 배포 자격증명이 함께 털렸습니다. 공격자는 저장소에 들어가 GitHub Actions 워크플로로 npm 배포 토큰을 훔친 뒤 악성 버전을 npm에 직접 올렸습니다. [공식] ([Jscrambler, Security Incident Postmortem: Malicious Versions of the jscrambler npm Package (2026.7.16)](https://jscrambler.com/blog/security-incident-postmortem-jscrambler/))
- 악성 버전은 8.14.0·8.16.0·8.17.0·8.18.0·8.20.0 다섯 개이고, 안전한 버전은 8.22.0입니다. 8.18.0은 7월 13일에야 악성으로 확인됐고, 이 버전에 묶인 Jscrambler 패키지 4개도 교체됐습니다. [공식] ([Jscrambler, Security Incident Postmortem: Malicious Versions of the jscrambler npm Package (2026.7.16)](https://jscrambler.com/blog/security-incident-postmortem-jscrambler/))
- 악성코드는 preinstall 훅에서 실행돼 소스코드, 개발·클라우드 자격증명, AI 코딩 도구 설정, 암호화폐 지갑, 브라우저·메신저 데이터를 노렸습니다. [보도] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))
- 문자열마다 ChaCha20-Poly1305로 난독화했다고 Socket이 분석했습니다. [보도] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))

## 3. 재발 방지 점검 포인트

- **배포 자격증명:** npm 배포는 장기 토큰 대신 신뢰된 배포(trusted publishing)와 2단계 인증으로 묶습니다.
- **설치 스크립트:** 빌드 환경에서 의존성 설치 시 preinstall 등 설치 스크립트 실행을 기본 차단합니다.
- **피해 줄이기:** 악성 버전을 받은 환경은 침해로 보고 키를 모두 교체합니다.

## 참고 자료

- BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.7.13): https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026
- Jscrambler, Security Incident Postmortem: Malicious Versions of the jscrambler npm Package (2026.7.16): https://jscrambler.com/blog/security-incident-postmortem-jscrambler/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
