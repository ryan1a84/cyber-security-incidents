# [사고 기록] SmarterTools (미국)

> 한 줄 요약: 사내 윈도 서버 12대·보조 데이터센터 침해. 방치된 SmarterMail VM 인증 우회 취약점.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0209-SMARTERTOOLS |
| 대상 | SmarterTools (미국) |
| 구분 | 해외 |
| 발생일 | 1.29 |
| 공개일 | 2.3 |
| 유형 | 랜섬웨어 |
| 피해 | 사내 윈도 서버 12대·보조 데이터센터 침해 |
| 원인 | 방치된 SmarterMail VM 인증 우회 취약점 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 메일 서버 제품 SmarterMail 개발사 SmarterTools가 2월 3일 커뮤니티 글에서 사내망이 뚫렸다고 공개했습니다 [공식]. 직원이 따로 만든 뒤 업데이트하지 않은 SmarterMail VM이 입구였고, Warlock 랜섬웨어 조직이 AD로 옆 서버까지 퍼졌습니다 [보도].

## 2. 공격 기법

- 1월 29일 침투당했고, 회사는 '직원이 만든 VM 하나를 몰랐고 업데이트도 안 되고 있었다'고 밝혔습니다. [공식] ([BleepingComputer, Hackers breach SmarterTools network using flaw in its own software (2026.2)](https://www.bleepingcomputer.com/news/security/hackers-breach-smartertools-network-using-flaw-in-its-own-software/))
- 입구는 관리자 비밀번호를 재설정할 수 있는 SmarterMail 인증 우회 CVE-2026-23760이었고, CISA가 악용 중이라고 한 CVE-2026-24423도 시도됐습니다. [보도] ([BleepingComputer, Hackers breach SmarterTools network using flaw in its own software (2026.2)](https://www.bleepingcomputer.com/news/security/hackers-breach-smartertools-network-using-flaw-in-its-own-software/))
- 공격자는 Active Directory로 옆 이동해 사무망 윈도 서버 12대와 테스트·호스팅용 보조 데이터센터를 장악한 뒤 약 1주일 있다가 암호화를 시도했습니다. [보도] ([BleepingComputer, Hackers breach SmarterTools network using flaw in its own software (2026.2)](https://www.bleepingcomputer.com/news/security/hackers-breach-smartertools-network-using-flaw-in-its-own-software/))
- ReliaQuest는 Warlock을 Storm-2603과 연결했습니다. 암호화는 EDR이 막았고 백업으로 복구했으며, 고객 데이터는 직접 영향이 없다고 했습니다. [보도] ([BleepingComputer, Hackers breach SmarterTools network using flaw in its own software (2026.2)](https://www.bleepingcomputer.com/news/security/hackers-breach-smartertools-network-using-flaw-in-its-own-software/))

## 3. 재발 방지 점검 포인트

- **자산 목록:** 직원이 임의로 띄운 VM도 자산 목록에 자동으로 올라오게 하고, 목록 밖 외부 노출 서버를 정기 스캔합니다.
- **패치:** 인증 우회처럼 악용 중인 취약점은 자사 제품이라도 사내 인스턴스부터 먼저 올립니다.
- **옆 이동:** 메일 서버에서 AD로 이어지는 관리 권한을 끊고, 새 서버의 도메인 관리자 로그인을 감시합니다.

## 참고 자료

- BleepingComputer, Hackers breach SmarterTools network using flaw in its own software (2026.2): https://www.bleepingcomputer.com/news/security/hackers-breach-smartertools-network-using-flaw-in-its-own-software/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks
- SmarterTools, Summary of SmarterTools Breach and SmarterMail CVEs (2026.2.3): https://portal.smartertools.com/community/a97747/summary-of-smartertools-breach-and-smartermail-cves.aspx

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
