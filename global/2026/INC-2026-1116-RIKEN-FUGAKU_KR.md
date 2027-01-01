# [사고 기록] 이화학연구소 (슈퍼컴퓨터 후가쿠 운용계, 일본)

> 한 줄 요약: 사용자 인증정보 유출 가능성, 최대 4,597명(보도). 후가쿠 운용계 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1116-RIKEN-FUGAKU |
| 대상 | 이화학연구소 (슈퍼컴퓨터 후가쿠 운용계, 일본) |
| 구분 | 해외 |
| 발생일 | 11.12 |
| 공개일 | 11.16 |
| 유형 | 정보 유출 |
| 피해 | 사용자 인증정보 유출 가능성, 최대 4,597명(보도) |
| 원인 | 후가쿠 운용계 무단 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 이화학연구소(RIKEN) 계산과학연구센터가 11월 16일 슈퍼컴퓨터 후가쿠 운용계 무단 접근을 발표했습니다 [공식].
- 사용자 인증 시스템에 등록된 정보가 빠져나갔을 가능성이 있고, 보도는 최대 4,597명과 시스템 오프라인 전환을 전했습니다 [보도].

## 2. 공격 기법

- 11월 12일 운용계에 무단 접근이 있었고, 발표는 리큐(理究) 시스템도 함께 다뤘습니다. [공식] ([ScanNetSecurity, 理化学研究所 スーパーコンピュータ「富岳」運用系への不正アクセス (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/20/56862.html))
- 후가쿠를 오프라인으로 돌렸고 영향 사용자는 최대 4,597명입니다. [보도] ([Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12)](https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: ScanNetSecurity 기사, Cyber Management Alliance 11월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 연구자가 접속하는 로그인 노드와 인증 시스템 계정부터 점검합니다.
- **공동 이용 계정:** 외부 사용자 계정에 MFA와 만료 관리를 겁니다.

## 참고 자료

- ScanNetSecurity, 理化学研究所 スーパーコンピュータ「富岳」運用系への不正アクセス (2026.11.20): https://scan.netsecurity.ne.jp/article/2026/11/20/56862.html
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
