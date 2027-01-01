# [사고 기록] Athene (연금보험, Apollo 계열, 미국)

> 한 줄 요약: 다수 개인정보 접근 추정(인원·항목 미공개). 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1214-ATHENE |
| 대상 | Athene (연금보험, Apollo 계열, 미국) |
| 구분 | 해외 |
| 발생일 | 12.9 탐지 |
| 공개일 | 12.14 |
| 유형 | 정보 유출 |
| 피해 | 다수 개인정보 접근 추정(인원·항목 미공개) |
| 원인 | 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- Athene가 12월 9일 침입을 탐지했고 12월 14일 미국 증권거래위원회 공시로 공개했습니다. 상당수 사람의 개인정보에 접근한 것으로 보고 조사하고 있습니다. [공식]
- 일부 시스템을 내렸지만 업무는 대부분 이어졌습니다. 회사나 고객 자금 손실은 확인되지 않았습니다. [공식]

## 2. 공격 기법

- 회사는 자체 AI 도구가 침입 탐지에 도움이 됐다고 밝혔습니다. [보도] ([SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12)](https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/))
- 차단 뒤 정보나 시스템 접근 요청에 본인확인을 강화했습니다. [공식] ([미국 증권거래위원회, Athene Holding Ltd. Form 8-K (2026.12)](https://www.sec.gov/Archives/edgar/data/1527469/000152746926000095/ahl-20261214.htm))
- 침투 방법·취약점 종류는 미공개입니다. [공식] ([미국 증권거래위원회, Athene Holding Ltd. Form 8-K (2026.12)](https://www.sec.gov/Archives/edgar/data/1527469/000152746926000095/ahl-20261214.htm))
- 찾아본 곳: Athene 공시, SecurityWeek.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 공개되기 전까지는 외부 노출 시스템과 관리자 계정의 최근 접속 기록부터 점검합니다.
- **계약자 정보 분리:** 연금 계약자의 식별정보와 계좌정보를 나눠 저장하고 대량 조회에 경보를 겁니다.

## 참고 자료

- 미국 증권거래위원회, Athene Holding Ltd. Form 8-K (2026.12.14): https://www.sec.gov/Archives/edgar/data/1527469/000152746926000095/ahl-20261214.htm
- SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12.16): https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
