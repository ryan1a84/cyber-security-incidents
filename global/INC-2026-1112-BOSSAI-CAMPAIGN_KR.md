# [사고 기록] BossAI AI 에이전트 공격 (대만·멕시코·태국 등 11개국)

> 한 줄 요약: 약 10개 조직 침투, 구급 의료기록 등 유출. AI 에이전트 12개로 정찰·스캔·익스플로잇 자동화.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1112-BOSSAI-CAMPAIGN |
| 대상 | BossAI AI 에이전트 공격 (대만·멕시코·태국 등 11개국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 11.4 |
| 유형 | 정보 유출 |
| 피해 | 약 10개 조직 침투, 구급 의료기록 등 유출 |
| 원인 | AI 에이전트 12개로 정찰·스캔·익스플로잇 자동화 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- Acronis는 11월 4일 대만 화롄의 1인 공격자가 AI 에이전트 12개(9개 가동)로 11개국 수백 개 조직을 자동 공격했다고 발표했습니다 [보도].
- 대만·멕시코·태국의 약 10개 조직에서 무단 접근이나 데이터 탈취가 있었고, 타이베이 7개 구 응급 출동 기록과 2018년 이후 구급 의료기록이 나갔습니다 [보도].

## 2. 공격 기법

- 오픈소스 침투 테스트 프레임워크와 MCP 서버로 Nmap·SQLmap·Metasploit를 연결해 정찰부터 공격까지 자동화했습니다. [보도] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- 확인된 침투 지점은 태국 대학의 SQL 인젝션, 대만 소방 출동 시스템 업체 DB 관리 화면의 기본 root 계정, 로그인 없이 열리던 타이베이 소방 의료기록 시스템 등입니다. [보도] ([Acronis TRU, BOSSAI: Inside the AI attack mesh that targeted Taiwan's emergency services (2026.11.4)](https://www.acronis.com/tru/posts/bossai-inside-the-ai-attack-mesh-that-targeted-taiwans-emergency-services))
- 상용 AI 모델이 일부 요청을 거부하자 로컬에 둔 변형 모델을 썼습니다. [보도] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- 정부·은행·군·대학·상용 플랫폼을 노렸고, 오탐도 많았습니다. [보도] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))

## 3. 재발 방지 점검 포인트

- **알려진 취약점:** SQL 인젝션과 기본 계정, 로그인 없이 열리는 화면을 외부 점검으로 먼저 없앱니다.
- **자동 스캔:** 짧은 시간 연속 스캔·공격 요청을 WAF·IPS에서 묶어 차단합니다.
- **의료 기록:** 구급·의료 기록 시스템을 인터넷에서 바로 닿지 않게 둡니다.

## 참고 자료

- BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11.12): https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378
- Acronis TRU, BOSSAI: Inside the AI attack mesh that targeted Taiwan's emergency services (2026.11.4): https://www.acronis.com/tru/posts/bossai-inside-the-ai-attack-mesh-that-targeted-taiwans-emergency-services

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
