# [사고 기록] Jscrambler npm 패키지 (보안 업체 배포 패키지, 여러 나라)

> 한 줄 요약: JS 보호 솔루션 업체 npm 배포 자격증명 탈취로 정보탈취 악성 버전 배포. 2시간 동안 1,479회 내려받힘.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0711-JSCRAMBLER-NPM |
| 대상 | Jscrambler npm 패키지 (보안 업체 배포 패키지, 여러 나라) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.11 |
| 유형 | 공급망 |
| 피해 | 악성 버전 2시간 배포, 1,479회 다운로드 |
| 원인 | npm 배포 자격증명 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- JavaScript 보호 솔루션 업체 Jscrambler가 7월 11일(토) 자사 npm 패키지에 악성 버전이 무단 배포됐다고 알렸습니다 [공식].
- 악성 버전은 약 2시간 공개돼 1,479회 내려받혔습니다. 정상 패키지 주간 다운로드는 약 1만 7천 회입니다.
- 내려받은 개발 환경에서 키·자격증명이 털렸을 수 있어 피해 규모를 큼(사용자 PC 악성코드)으로 분류했습니다.

## 2. 공격 기법

- 회사는 "npm 배포 자격증명이 탈취돼" 악성 버전이 올라갔다고 밝히고 해당 자격증명을 폐기했습니다. [공식] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))
- 악성 버전은 8.14·8.16·8.17·8.20이고, 안전한 버전은 8.22입니다. 이 패키지에 의존하는 Jscrambler 패키지 4개도 교체됐습니다. [보도] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))
- 악성코드는 preinstall 훅에서 실행돼 소스코드, 개발·클라우드 자격증명, AI 코딩 도구 설정, 암호화폐 지갑, 브라우저·메신저 데이터를 노렸습니다. [보도] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))
- 문자열마다 ChaCha20-Poly1305로 난독화했다고 Socket이 분석했습니다. [보도] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))

## 3. 재발 방지 점검 포인트

- **배포 자격증명:** npm 배포는 장기 토큰 대신 신뢰된 배포(trusted publishing)와 2단계 인증으로 묶습니다.
- **설치 스크립트:** 빌드 환경에서 의존성 설치 시 preinstall 등 설치 스크립트 실행을 기본 차단합니다.
- **피해 줄이기:** 악성 버전을 받은 환경은 침해로 보고 키를 모두 교체합니다.

## 참고 자료

- BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.7.13): https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
