# [사고 기록] FinCEN(미 재무부) (미국)

> 한 줄 요약: BSA 전자 신고 일괄 제출 중단, 신고 기한 12.30으로 연장. 일부 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1124-FINCEN |
| 대상 | FinCEN(미 재무부) (미국) |
| 구분 | 해외 |
| 발생일 | 11.18 |
| 공개일 | 11.24 |
| 유형 | 서비스 중단 |
| 피해 | BSA 전자 신고 일괄 제출 중단, 신고 기한 12.30으로 연장 |
| 원인 | 일부 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미 재무부 금융범죄단속네트워크(FinCEN)가 일부 시스템에 대한 무단 접근을 확인하고 전자 신고 시스템을 내렸습니다 [공식].
- 11월 18일~12월 29일 기한의 BSA 신고를 12월 30일까지 늦추고, 실소유자(BOI) 보고 기한도 연장했습니다 [공식].

## 2. 공격 기법

- FinCEN은 공격자가 시스템 일부에 무단 접근했고 범위와 영향을 조사 중이라고 밝혔습니다. [공식] ([BankInfoSecurity, Treasury FinCEN Cyber Incident Disrupts Regulatory Filings (2026.11)](https://www.bankinfosecurity.com/treasury-fincen-cyber-incident-disrupts-regulatory-filings-a-33523))
- 11월 18일 저녁부터 BSA E-Filing 일괄 전송(SDTM)에 장애가 났고, 약 1주일 일괄 제출이 막혔습니다. [보도] ([BankInfoSecurity, Treasury FinCEN Cyber Incident Disrupts Regulatory Filings (2026.11)](https://www.bankinfosecurity.com/treasury-fincen-cyber-incident-disrupts-regulatory-filings-a-33523))
- 침투 방법·취약점 종류는 미공개입니다. FBI·CISA와 함께 조사 중입니다. 찾아본 곳: BankInfoSecurity, 보안 매체 검색. [보도] ([BankInfoSecurity, Treasury FinCEN Cyber Incident Disrupts Regulatory Filings (2026.11)](https://www.bankinfosecurity.com/treasury-fincen-cyber-incident-disrupts-regulatory-filings-a-33523))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 금융기관 신고를 받는 외부 연동 경로(일괄 전송·API)의 계정과 접근 기록부터 점검합니다.
- **대체 수단:** 일괄 전송이 멈출 때 쓸 수동 접수 절차와 기한 연장 기준을 미리 정해 둡니다.

## 참고 자료

- BankInfoSecurity, Treasury FinCEN Cyber Incident Disrupts Regulatory Filings (2026.11.25): https://www.bankinfosecurity.com/treasury-fincen-cyber-incident-disrupts-regulatory-filings-a-33523

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
