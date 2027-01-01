# [사고 기록] 프랑스 재정총국 FICOBA (프랑스)

> 한 줄 요약: 120만 계좌 IBAN·예금주 신원·주소 열람. 부처 간 정보교환용 공무원 계정 도용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0218-FICOBA |
| 대상 | 프랑스 재정총국 FICOBA (프랑스) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.18 |
| 유형 | 정보 유출 |
| 피해 | 120만 계좌 IBAN·예금주 신원·주소 열람 |
| 원인 | 부처 간 정보교환용 공무원 계정 도용 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 프랑스 전국 은행계좌 등록부 FICOBA에 1월 말부터 무단 접근이 있었다고 재정총국(DGFiP)이 2월 18일 발표했습니다 [공식]. 부처 간 정보교환 권한을 가진 공무원 계정을 도용한 것으로, 약 120만 계좌가 대상입니다 [공식].

## 2. 공격 기법

- 1월 말부터 공격자가 부처 간 정보교환용 접근 권한을 가진 공무원의 자격증명을 도용해 접속했습니다. [공식] ([프랑스 재정총국(impots.gouv.fr), Accès illégitimes au fichier national des comptes bancaires (FICOBA) (2026.2)](https://impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba))
- 노출 정보는 계좌 정보(RIB·IBAN), 예금주 신원과 주소이며, 2월 27일 갱신에서 납세자 번호는 열람되지 않았다고 정정했습니다. [공식] ([프랑스 재정총국(impots.gouv.fr), Accès illégitimes au fichier national des comptes bancaires (FICOBA) (2026.2)](https://impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba))
- 즉시 접근을 제한하고 ANSSI와 함께 조사하며 CNIL 신고·형사 고소를 했습니다. [공식] ([프랑스 재정총국(impots.gouv.fr), Accès illégitimes au fichier national des comptes bancaires (FICOBA) (2026.2)](https://impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba))
- 잔액 조회나 거래는 할 수 없었다고 당국은 밝혔습니다. [보도] ([SOCRadar, Major Cyber Attacks of February 2026 (2026.3)](https://socradar.io/blog/major-cyber-attacks-february-2026/))

## 3. 재발 방지 점검 포인트

- **기관 간 연계 계정:** 다른 부처에 내준 조회 계정에 MFA와 접속 위치 제한을 겁니다.
- **대량 조회 탐지:** 한 계정의 하루 조회량·조회 패턴을 기준선과 비교해 이상 조회를 바로 막습니다.
- **피해 줄이기:** 업무 목적별로 조회 범위를 좁혀 계정 하나로 전체 등록부를 훑지 못하게 합니다.

## 참고 자료

- 프랑스 재정총국(impots.gouv.fr), Accès illégitimes au fichier national des comptes bancaires (FICOBA) (2026.2): https://impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba
- SOCRadar, Major Cyber Attacks of February 2026 (2026.3): https://socradar.io/blog/major-cyber-attacks-february-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
