# [사고 기록] Opsshield cPGuard 업데이트 서버 (여러 나라)

> 한 줄 요약: 서버 약 2,950대 백도어, 결제 기록 약 7,900건. 체험 계정으로 라이선스 서버 명령 실행, 서명 키 탈취.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1103-OPSSHIELD-CPGUARD |
| 대상 | Opsshield cPGuard 업데이트 서버 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 11.1 (체험 계정 등록), 11.2 악성 스크립트 배포 |
| 공개일 | 11.3 |
| 유형 | 공급망 |
| 피해 | 서버 약 2,950대 백도어, 결제 기록 약 7,900건 |
| 원인 | 체험 계정으로 라이선스 서버 명령 실행, 서명 키 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 서버 보안 제품 cPGuard의 업데이트 체계로 악성 스크립트가 배포돼 약 2,950대 서버에 백도어가 심겼습니다 [공식].
- /etc/shadow, root SSH 키, MySQL root 비밀번호, 셸 기록이 빠져나갔고 결제 기록 약 7,900건도 유출됐습니다 [공식].

## 2. 공격 기법

- 공격자는 가짜 신원으로 체험 계정을 만들고 결제 포털 요청으로 라이선스 서버에서 명령을 실행했습니다. [공식] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- 이어 업데이트 서명 키를 훔쳐 5.88.12~5.88.19 버전에 악성 스크립트를 넣었습니다. [공식] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- 처음엔 자격증명 탈취로 설명했다가 정정 공지에서 경로를 바로잡았습니다. [보도] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- 5.88.26에서 백도어를 지우고 라이선스 키를 다시 발급했습니다. [공식] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))

## 3. 재발 방지 점검 포인트

- **결제 포털:** 고객용 포털 입력이 내부 서버 명령으로 이어지지 않게 입력 검증과 권한을 분리합니다.
- **서명 키:** 업데이트 서명 키는 HSM 등 별도 장비에 두고 빌드 서버에서 꺼낼 수 없게 합니다.
- **배포 감시:** 서명은 맞아도 내용이 바뀐 업데이트를 배포 전 비교 검증으로 잡습니다.

## 참고 자료

- BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11.5): https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
