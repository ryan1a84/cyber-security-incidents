# [사고 기록] Klue 경유 Salesforce 데이터 탈취 (LastPass·BeyondTrust 등, 캐나다·미국)

> 한 줄 요약: 13곳 이상 CRM·지원 데이터 유출. 방치된 연동 자격증명으로 OAuth 토큰 탈취.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0617-KLUE-SALESFORCE |
| 대상 | Klue 경유 Salesforce 데이터 탈취 (LastPass·BeyondTrust 등, 캐나다·미국) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 6.17 |
| 유형 | 공급망 |
| 피해 | 13곳 이상 CRM·지원 데이터 유출 |
| 원인 | 방치된 연동 자격증명으로 OAuth 토큰 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 경쟁사 분석 SaaS Klue가 뚫려, Klue와 연결된 고객사 Salesforce에서 CRM 자료가 대량으로 빠져나갔습니다 [보도].
- LastPass·BeyondTrust·HackerOne·Recorded Future 등 보안 회사 다수가 피해를 확인했습니다 [공식].
- 2025년 Salesloft Drift 사고와 같은 SaaS 연동 토큰 경유 공급망 사고입니다 [추정].

## 2. 공격 기법

- 6월 17일 Salesforce가 경고를 냈고 같은 날 공격 사실이 보도됐습니다. [보도] ([BleepingComputer, Klue OAuth breach linked to Icarus Salesforce data theft attacks (2026.6)](https://bleepingcomputer.com/news/security/klue-oauth-breach-linked-to-icarus-salesforce-data-theft-attacks))
- 공격자는 Klue가 시제품 연동용으로 만들어 두고 쓰지 않던, 그러나 살아 있던 자격증명으로 들어왔습니다. [보도] ([BleepingComputer, Klue OAuth breach linked to Icarus Salesforce data theft attacks (2026.6)](https://bleepingcomputer.com/news/security/klue-oauth-breach-linked-to-icarus-salesforce-data-theft-attacks))
- Klue 환경에서 Battlecards 연동용 고객 OAuth 토큰을 훔쳐 연결된 Salesforce에 직접 질의했습니다. [보도] ([BleepingComputer, Klue OAuth breach linked to Icarus Salesforce data theft attacks (2026.6)](https://bleepingcomputer.com/news/security/klue-oauth-breach-linked-to-icarus-salesforce-data-theft-attacks))
- 자동화 스크립트로 Salesforce 데이터를 대량 내보냈고, 고객사들은 자사 내부 시스템은 뚫리지 않았다고 통지했습니다. [보도] ([SecurityWeek, BeyondTrust, LastPass impacted by Klue Salesforce incident (2026.6)](https://www.securityweek.com/beyondtrust-lastpass-impacted-by-klue-salesforce-incident/amp/))
- LastPass·8x8·Pendo·BeyondTrust·HackerOne·Huntress·Insurity·Jamf·OneTrust·Recorded Future·Snyk·Sprout Social·Tanium 13곳이 피해를 확인했습니다. [공식] ([SecurityWeek, BeyondTrust, LastPass impacted by Klue Salesforce incident (2026.6)](https://www.securityweek.com/beyondtrust-lastpass-impacted-by-klue-salesforce-incident/amp/))
- 신생 협박 그룹 'Icarus' 소행이며 ShinyHunters와는 관계없는 것으로 보도됐습니다. [보도] ([BleepingComputer, Klue OAuth breach linked to Icarus Salesforce data theft attacks (2026.6)](https://bleepingcomputer.com/news/security/klue-oauth-breach-linked-to-icarus-salesforce-data-theft-attacks))

## 3. 재발 방지 점검 포인트

- **연동 자격증명:** 시제품·PoC용으로 만든 연동 계정과 토큰을 목록화해 쓰지 않으면 바로 폐기합니다.
- **연결 앱:** Salesforce 연결 앱(Connected App) 권한을 최소로 줄이고 IP 제한·토큰 수명을 겁니다.
- **대량 내보내기:** 연동 앱 계정의 대량 조회·Bulk API 호출을 경보로 잡습니다.

## 참고 자료

- BleepingComputer, Klue OAuth breach linked to Icarus Salesforce data theft attacks (2026.6.18): https://bleepingcomputer.com/news/security/klue-oauth-breach-linked-to-icarus-salesforce-data-theft-attacks
- SecurityWeek, BeyondTrust, LastPass impacted by Klue Salesforce incident (2026.6.24): https://www.securityweek.com/beyondtrust-lastpass-impacted-by-klue-salesforce-incident/amp/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
