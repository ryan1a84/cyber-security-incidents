# [사고 기록] 온트랙 (OnTrac·LaserShip, 미국)

> 한 줄 요약: 미국 택배사 사내망 침입으로 고객 정보 유출. 피해 규모·항목·경로 대부분 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0724-ONTRAC |
| 대상 | 온트랙 (OnTrac·LaserShip, 미국) |
| 구분 | 해외 |
| 발생일 | 3.20 |
| 공개일 | 7.24 |
| 유형 | 정보 유출 |
| 피해 | 고객 이름 등 유출, 규모 미공개 |
| 원인 | 사내 네트워크 침입, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 택배사 온트랙(옛 LaserShip)이 사내 네트워크 침해로 고객 정보가 유출됐다고 고객에게 알렸습니다 [공식].
- 3월 20~22일 파일 접근이 있었고 3월 23일 탐지했습니다. 공개는 7월에 이뤄졌습니다.

## 2. 공격 기법

- 공격자는 3월 20~22일 일부 파일에 접근했고, 회사는 3월 23일 이를 탐지했습니다. [공식] ([BleepingComputer, OnTrac notifies customers of data breach after network hack (2026.07)](https://bleepingcomputer.com/news/security/ontrac-notifies-customers-of-data-breach-after-network-hack))
- 통지문 견본에서 항목이 가려져 이름 외에 어떤 정보가 나갔는지는 확인되지 않았습니다. [공식] ([BleepingComputer, OnTrac notifies customers of data breach after network hack (2026.07)](https://bleepingcomputer.com/news/security/ontrac-notifies-customers-of-data-breach-after-network-hack))
- 회사는 데이터가 "다시 확보돼 유포되지 않도록" 조치했다고 밝혔습니다. 매체는 이 문구가 협상 가능성을 시사한다고 봤습니다. [공식] ([BleepingComputer, OnTrac notifies customers of data breach after network hack (2026.07)](https://bleepingcomputer.com/news/security/ontrac-notifies-customers-of-data-breach-after-network-hack))
- 찾아본 곳: BleepingComputer, CM-Alliance 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 사내망 원격 접속 경로와 외부 노출 서버 패치 상태부터 점검합니다.
- **통지 지연:** 탐지 뒤 넉 달 걸린 통지 기간을 줄이도록 영향 분석 절차를 미리 준비합니다.

## 참고 자료

- BleepingComputer, OnTrac notifies customers of data breach after network hack (2026.7.24): https://bleepingcomputer.com/news/security/ontrac-notifies-customers-of-data-breach-after-network-hack
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
