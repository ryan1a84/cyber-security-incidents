# [사고 기록] Osaic Wealth (증권·자산관리, 미국)

> 한 줄 요약: 333만 명, 이름·SSN·계좌번호. 불법 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1202-OSAIC-WEALTH |
| 대상 | Osaic Wealth (증권·자산관리, 미국) |
| 구분 | 해외 |
| 발생일 | 11.1~11.9 |
| 공개일 | 12.2 |
| 유형 | 정보 유출 |
| 피해 | 333만 명, 이름·SSN·계좌번호 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 독립 증권사·투자자문사 Osaic(옛 Advisor Group)이 약 333만 명 개인정보 유출을 주 정부에 신고했습니다 [공식].
- 범행을 주장한 조직은 아직 없습니다 [보도].

## 2. 공격 기법

- 11월 1일~9일 공격자가 시스템에 접근했고 11월 9일 무단 접근 증거를 찾았습니다. [공식] ([SecurityWeek, Osaic Wealth Data Breach Affects 3.3 Million Individuals (2026.12)](https://www.securityweek.com/osaic-wealth-data-breach-affects-3-3-million-individuals/))
- 오리건주 신고 기준 3,336,120명이며 이름·SSN·계좌번호·이메일·전화번호 등 고객 정보가 저장된 시스템이었습니다. [공식] ([SecurityWeek, Osaic Wealth Data Breach Affects 3.3 Million Individuals (2026.12)](https://www.securityweek.com/osaic-wealth-data-breach-affects-3-3-million-individuals/))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: SecurityWeek(캘리포니아·오리건 신고 인용), Privacy Guides 주간 정리. [보도] ([SecurityWeek, Osaic Wealth Data Breach Affects 3.3 Million Individuals (2026.12)](https://www.securityweek.com/osaic-wealth-data-breach-affects-3-3-million-individuals/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 계좌·SSN이 저장된 시스템에 닿는 외부 경로와 관리자 계정부터 점검합니다.
- **고위험 항목:** SSN·계좌번호는 별도 암호화하고 대량 조회를 탐지합니다.

## 참고 자료

- SecurityWeek, Osaic Wealth Data Breach Affects 3.3 Million Individuals (2026.12.2): https://www.securityweek.com/osaic-wealth-data-breach-affects-3-3-million-individuals/
- Privacy Guides, Data Breach Roundup (Nov 27 - Dec 3, 2026) (2026.12.4): https://www.privacyguides.org/news/2026/12/04/data-breach-roundup-nov-27-dec-3-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
