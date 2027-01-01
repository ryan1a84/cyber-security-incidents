# [사고 기록] 업바운드 그룹 (Upbound·Acima, 미국)

> 한 줄 요약: 렌탈·리스 기업 고객 정보·문서 탈취 뒤 Acima 리스 사기로 약 1,300만 달러 손실. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0722-UPBOUND-ACIMA |
| 대상 | 업바운드 그룹 (Upbound·Acima, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.22 |
| 유형 | 정보 유출·금융 사기 |
| 피해 | 탈취 정보로 약 1,300만 달러 부정 리스 |
| 원인 | 고객 정보·문서 탈취, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 옛 Rent-A-Center인 업바운드 그룹이 SEC 공시에서 사이버 침해로 빼낸 고객 정보와 문서가 리스 사기에 쓰였다고 밝혔습니다 [공식].
- 2분기 Acima 부문에서 약 1,300만 달러 손실이 났습니다. 탈취 정보가 금전 피해로 바로 이어진 사례입니다.

## 2. 공격 기법

- 회사는 "일부 민감하지 않은 고객 정보와 기타 문서"가 무단으로 빠져나갔다고 공시했습니다. [공식] ([BleepingComputer, Upbound says hack caused $13 million in fraudulent Acima leases (2026.07)](https://bleepingcomputer.com/news/security/upbound-says-hack-caused-13-million-in-fraudulent-acima-leases))
- 공격자는 이 정보로 Acima 시스템에서 가짜 리스 계약을 맺어 물건을 받아 갔고, Acima는 판매점에 대금을 치렀지만 리스료는 들어오지 않았습니다. [공식] ([BleepingComputer, Upbound says hack caused $13 million in fraudulent Acima leases (2026.07)](https://bleepingcomputer.com/news/security/upbound-says-hack-caused-13-million-in-fraudulent-acima-leases))
- 피해 고객 수와 침투 방법, 탐지 날짜는 공개되지 않았습니다. [보도] ([BleepingComputer, Upbound says hack caused $13 million in fraudulent Acima leases (2026.07)](https://bleepingcomputer.com/news/security/upbound-says-hack-caused-13-million-in-fraudulent-acima-leases))
- 찾아본 곳: BleepingComputer, CM-Alliance 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 신원 문서가 저장된 시스템에 닿는 계정과 외부 경로를 점검합니다.
- **리스 심사:** 신원 문서가 새어 나갔을 때를 가정해 같은 문서·연락처로 몰리는 신규 계약을 묶어 탐지합니다.

## 참고 자료

- BleepingComputer, Upbound says hack caused $13 million in fraudulent Acima leases (2026.7.22): https://bleepingcomputer.com/news/security/upbound-says-hack-caused-13-million-in-fraudulent-acima-leases
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
