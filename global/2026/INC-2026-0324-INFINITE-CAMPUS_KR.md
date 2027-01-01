# [사고 기록] Infinite Campus (학사관리 SaaS, 미국)

> 한 줄 요약: 학사관리 업체 직원 Salesforce 계정이 뚫려 교직원 연락처 유출, ShinyHunters가 협박.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0324-INFINITE-CAMPUS |
| 대상 | Infinite Campus (학사관리 SaaS, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.24 |
| 유형 | 정보 유출 |
| 피해 | 직원 Salesforce 계정 침해, 학교 교직원 연락처 유출 |
| 원인 | 직원 Salesforce 계정 탈취(ShinyHunters 협박) |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 학교 3,200여 곳이 쓰는 학사관리 SaaS Infinite Campus가 3월 24일 고객에게 침해를 알렸습니다 [공식].
- ShinyHunters가 전날 유출 사이트에 "최종 경고"를 올리고 협상 기한을 3월 25일로 걸었습니다 [주장].

## 2. 공격 기법

- 회사는 해커가 직원 한 명의 Salesforce 계정에 접근했다고 밝혔고, 계정이 어떻게 뚫렸는지는 밝히지 않았습니다. [공식] ([BleepingComputer, Infinite Campus warns of breach after ShinyHunters claims data theft (2026.3)](https://www.bleepingcomputer.com/news/security/infinite-campus-warns-of-breach-after-shinyhunters-claims-data-theft/))
- 유출 정보는 대부분 학교 홈페이지에 공개된 교직원 이름·연락처이고 고객 DB 접근은 없었다고 했습니다. [공식] ([BleepingComputer, Infinite Campus warns of breach after ShinyHunters claims data theft (2026.3)](https://www.bleepingcomputer.com/news/security/infinite-campus-warns-of-breach-after-shinyhunters-claims-data-theft/))
- 회사는 IP 제한이 없는 사용자의 일부 고객용 서비스를 막고 협상은 하지 않겠다고 했습니다. [공식] ([BleepingComputer, Infinite Campus warns of breach after ShinyHunters claims data theft (2026.3)](https://www.bleepingcomputer.com/news/security/infinite-campus-warns-of-breach-after-shinyhunters-claims-data-theft/))

## 3. 재발 방지 점검 포인트

- **CRM 계정:** Salesforce 등 CRM에 피싱 방지 MFA와 접속 IP 제한을 겁니다.
- **대량 내보내기:** CRM 보고서·API 대량 조회를 경보로 올립니다.

## 참고 자료

- BleepingComputer, Infinite Campus warns of breach after ShinyHunters claims data theft (2026.3.24): https://www.bleepingcomputer.com/news/security/infinite-campus-warns-of-breach-after-shinyhunters-claims-data-theft/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
