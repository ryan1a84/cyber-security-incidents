# [사고 기록] ezTaxReturn (온라인 세금 신고, 미국)

> 한 줄 요약: 약 260만 명 이름·사회보장번호·W-2 급여 정보·세금 서류. 시스템 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-EZTAXRETURN |
| 대상 | ezTaxReturn (온라인 세금 신고, 미국) |
| 구분 | 해외 |
| 발생일 | 12.10 |
| 공개일 | 12.21 |
| 유형 | 정보 유출 |
| 피해 | 약 260만 명 이름·사회보장번호·W-2 급여 정보·세금 서류 |
| 원인 | 시스템 침해, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-31 |

## 1. 사건 개요

- 12.10: 침해가 있었고 같은 날 발견했습니다. 12.21 고객에게 알렸습니다. [보도]
- 위스콘신주와 오리건주 당국이 약 260만 명으로 공개했습니다. [보도]
- 미국 국세청의 신원 보호 PIN 발급은 1월 중순까지 멈춰 있어 허위 환급 신고를 막기 어렵습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. 회사의 공개 설명은 찾지 못했습니다. [보도] ([SecurityWeek, ezTaxReturn Data Breach Impacts 2.6 Million People (2026.12.30)](https://www.securityweek.com/eztaxreturn-data-breach-impacts-2-6-million-people/))
- 찾아본 곳: SecurityWeek, ForeThreat.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 지난 신고서는 온라인 DB에서 떼어 따로 암호화해 둡니다.
- **보관 기간:** 법정 보관이 끝난 세금 서류는 지웁니다.

## 참고 자료

- SecurityWeek, ezTaxReturn Data Breach Impacts 2.6 Million People (2026.12.30): https://www.securityweek.com/eztaxreturn-data-breach-impacts-2-6-million-people/
- ForeThreat, ezTaxReturn data breach (2026.12.30): https://forethreat.com/news/eztaxreturn-data-breach-2-6-million-customers-tax-information-dec-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
