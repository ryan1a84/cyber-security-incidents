# [사고 기록] Bell Canada (캐나다)

> 한 줄 요약: 기업 고객 연락처, 티켓 정보, 일부 장비 IP. 회선 주문 시스템(Maximo) 사전운영 환경 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1120-BELL-CANADA |
| 대상 | Bell Canada (캐나다) |
| 구분 | 해외 |
| 발생일 | 11.17 |
| 공개일 | 11.20 |
| 유형 | 정보 유출 |
| 피해 | 기업 고객 연락처, 티켓 정보, 일부 장비 IP |
| 원인 | 회선 주문 시스템(Maximo) 사전운영 환경 접근, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 자산·데이터 (추정) |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 캐나다 통신사 Bell이 기업 고객에게 회선 주문·개통용 Maximo 시스템의 사전운영(pre-production) 환경이 뚫렸다고 알렸습니다 [공식].
- 회사는 공격자를 "에이전틱(agentic) 공격자"라고 불렀지만 뜻과 배후는 밝히지 않았습니다 [공식].

## 2. 공격 기법

- 11월 17일 무단 접근자가 회선 주문·개통에 쓰는 Maximo 사전운영 환경에 들어왔습니다. [공식] ([BleepingComputer, Bell Canada says 'agentic' hacker stole enterprise customer data (2026.11)](https://www.bleepingcomputer.com/news/security/bell-canada-says-agentic-hacker-stole-enterprise-customer-data/))
- 빠져나간 데이터는 기업 고객 담당자 이름·직함·이메일·전화, 티켓 제목, 네트워크 장비 IP 일부입니다. 자격증명과 첨부 파일은 없었다고 했습니다. [공식] ([BleepingComputer, Bell Canada says 'agentic' hacker stole enterprise customer data (2026.11)](https://www.bleepingcomputer.com/news/security/bell-canada-says-agentic-hacker-stole-enterprise-customer-data/))
- 사전운영 환경에 실제 고객 데이터가 있었던 셈이라, 테스트 환경 데이터 관리가 무너진 것으로 봤습니다. [추정]
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: BleepingComputer, 보안 매체 검색. [보도] ([BleepingComputer, Bell Canada says 'agentic' hacker stole enterprise customer data (2026.11)](https://www.bleepingcomputer.com/news/security/bell-canada-says-agentic-hacker-stole-enterprise-customer-data/))

## 3. 재발 방지 점검 포인트

- **사전운영 환경:** 테스트·사전운영 환경에는 실데이터 대신 가명 데이터를 씁니다. (추정 경로 기준)
- **외부 노출:** 사전운영 환경의 외부 접근 경로와 계정을 운영 환경과 같은 기준으로 관리합니다.
- **사칭 대비:** 유출된 담당자 정보로 들어올 벤더 사칭 요청을 고객과 함께 경계합니다.

## 참고 자료

- BleepingComputer, Bell Canada says 'agentic' hacker stole enterprise customer data (2026.11.20): https://www.bleepingcomputer.com/news/security/bell-canada-says-agentic-hacker-stole-enterprise-customer-data/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
