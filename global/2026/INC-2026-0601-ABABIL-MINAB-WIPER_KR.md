# [사고 기록] 이란 연계 'Ababil of Minab' 파괴 공격 (미국·이스라엘·튀르키예)

> 한 줄 요약: LA 메트로 등 VM·DB·백업 삭제. 이란 정보부 연계 그룹 소행으로 보도.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0601-ABABIL-MINAB-WIPER |
| 대상 | 이란 연계 'Ababil of Minab' 파괴 공격 (미국·이스라엘·튀르키예) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 6.1 |
| 유형 | 서비스 중단 |
| 피해 | LA 메트로 등 VM·DB·백업 삭제 |
| 원인 | 원격 데스크톱 경유 침투 후 백업까지 파괴 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 이란 정보안보부(MOIS) 연계로 보이는 그룹이 미국 교통기관·기업과 이스라엘·튀르키예 기관의 시스템과 백업을 지웠습니다 [보도].
- 피해: LA 메트로, 남플로리다 지역교통청, UNIMAC, 차량 위치추적 서비스 Vyncs, 이스라엘·튀르키예 언론·대학·보험사.
- 돈을 요구하는 랜섬웨어가 아니라 복구 자체를 막는 파괴형 공격입니다. 백업이 운영 계정으로 지워지는 구조면 막을 수 없습니다 [추정].

## 2. 공격 기법

- 보안업체 Gambit Security가 6월 1일 공개한 보고서로 알려졌고, 공격자는 친이란 페르소나 'Ababil of Minab'을 썼습니다. [보도] ([Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6)](https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/))
- 포렌식 근거로 이스라엘 국가사이버국이 MOIS 소속으로 보는 Black Shadow와 연결됐습니다. [보도] ([Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6)](https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/))
- 남플로리다 지역교통청에는 프록시를 거친 원격 데스크톱 접속으로 들어왔습니다. 다른 피해 기관의 최초 침투 경로는 나오지 않았습니다. [보도] ([Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6)](https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/))
- LA 메트로에선 기관의 가상화 플랫폼으로 VM을 끄고 지웠고, Vyncs에선 Python 스크립트로 SQL Server 58대의 DB를 지우고 일일 백업 16개를 손으로 삭제했습니다. [보도] ([Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6)](https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/))
- 자체 C++ 도구 FileFiend로 드라이브·공유 폴더를 훑어 C2로 보냈고, 한 사건에선 AI 챗봇으로 파괴 스크립트를 다듬었습니다. [보도] ([Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6)](https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/))

## 3. 재발 방지 점검 포인트

- **원격 접속:** 인터넷에 열린 RDP는 VPN·MFA 뒤로 옮기고 프록시·해외 IP 접속을 막습니다. (추정 경로 기준)
- **가상화 관리:** 하이퍼바이저 관리 계정의 VM 일괄 종료·삭제를 실시간 경보로 잡습니다.
- **백업:** 운영 계정으로 지울 수 없는 오프라인·불변(immutable) 백업을 따로 둡니다.

## 참고 자료

- Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6.1): https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
