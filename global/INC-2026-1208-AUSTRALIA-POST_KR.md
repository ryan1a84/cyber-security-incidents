# [사고 기록] Australia Post (우정사업, 호주)

> 한 줄 요약: 고객 약 500만 명·직원 33.5만 명 개인정보. 고객·직원 데이터 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1208-AUSTRALIA-POST |
| 대상 | Australia Post (우정사업, 호주) |
| 구분 | 해외 |
| 발생일 | 12.4 (인지) |
| 공개일 | 12.8 |
| 유형 | 정보 유출 |
| 피해 | 고객 약 500만 명·직원 33.5만 명 개인정보 |
| 원인 | 고객·직원 데이터 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 12월 4일(금) 사고를 인지하고 12월 8일 공개했습니다. 고객 약 500만 명과 전·현직 직원 33.5만 명, 모두 약 530만 명이 대상입니다 [공식].
- 고객은 이름·주소·이메일, 직원은 여기에 전화번호·생년월일·급여·퇴직연금 펀드명까지 나갔습니다. 카드·계좌·세금번호·여권·운전면허는 없었다고 했습니다 [공식].
- 연말 택배 성수기였지만 우편·택배 운영엔 영향이 없고 사고는 차단됐다고 밝혔습니다 [공식].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [공식] ([SecurityWeek, Australia Post Data Breach Impacts 5.3 Million People (2026.12.9)](https://www.securityweek.com/australia-post-data-breach-impacts-5-3-million-people/amp/))
- "고객·직원 데이터 무단 접근"이라고만 밝혔고 어느 시스템인지도 공개하지 않았습니다. [보도] ([Cyber Daily, Australia Post discloses cyber attack, employee and customer data compromised (2026.12.9)](https://www.cyberdaily.au/security/14551-australia-post-discloses-cyber-attack-employee-customer-data-compromised))
- 찾아본 곳: Australia Post 발표를 다룬 SecurityWeek·Cyber Daily 보도.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객·직원 데이터가 함께 있는 시스템의 외부 접근 경로와 관리자 계정부터 점검합니다.
- **인사 데이터:** 퇴직자 급여·연금 정보처럼 보관 기한이 지난 인사 데이터를 정리합니다.

## 참고 자료

- SecurityWeek, Australia Post Data Breach Impacts 5.3 Million People (2026.12.9): https://www.securityweek.com/australia-post-data-breach-impacts-5-3-million-people/amp/
- Cyber Daily, Australia Post discloses cyber attack, employee and customer data compromised (2026.12.9): https://www.cyberdaily.au/security/14551-australia-post-discloses-cyber-attack-employee-customer-data-compromised

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
