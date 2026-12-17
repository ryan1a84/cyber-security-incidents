# [사고 기록] 어드밴테스트 Advantest (일본)

> 한 줄 요약: SSN·여권·운전면허·의료 정보 유출, 총원 미공개. 랜섬웨어, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0219-ADVANTEST |
| 대상 | 어드밴테스트 Advantest (일본) |
| 구분 | 해외 |
| 발생일 | 2.15 |
| 공개일 | 2.19 |
| 유형 | 랜섬웨어 |
| 피해 | SSN·여권·운전면허·의료 정보 유출, 총원 미공개 |
| 원인 | 랜섬웨어, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 반도체 테스트 장비 세계 1위 어드밴테스트가 사내 IT 환경에서 랜섬웨어가 퍼져 시스템을 격리했다고 발표했습니다 [공식]. 10월 미국 주 법무장관 신고에서 SSN·여권·운전면허·의료 정보가 빠져나간 사실이 확인됐지만 전체 인원은 밝히지 않았습니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 2월 15일(일본 시간) IT 환경에서 이상 활동을 탐지했고, 초기 조사에서 무단 접근한 제3자가 네트워크 일부에 랜섬웨어를 배포한 것으로 보인다고 했습니다. [공식] ([Advantest, Advantest Responds to Cybersecurity Incident (2026.2.19)](https://www.advantest.com/en/news/2026/20260219.html))
- 사고 대응 절차를 가동해 영향 시스템을 격리하고 외부 보안 전문가와 조사했습니다. [공식] ([Advantest, Advantest Responds to Cybersecurity Incident (2026.2.19)](https://www.advantest.com/en/news/2026/20260219.html))
- 10월 통지에서 이름·생년월일·SSN·여권·운전면허·의료·금융 정보가 서버에서 탈취됐다고 밝혔습니다. 캘리포니아 500명 이상 등 주별 신고만 있고 총원은 미공개입니다. [보도] ([SecurityWeek, Advantest Discloses Data Breach Months After Ransomware Attack (2026.10)](https://www.securityweek.com/advantest-discloses-data-breach-months-after-ransomware-attack/))
- 범행을 주장한 랜섬웨어 조직은 없습니다. [보도] ([SecurityWeek, Advantest Discloses Data Breach Months After Ransomware Attack (2026.10)](https://www.securityweek.com/advantest-discloses-data-breach-months-after-ransomware-attack/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 해외 법인을 포함한 사내 IT의 외부 노출 장비와 원격 접속 계정부터 점검합니다.
- **민감 정보 보관:** 인사·여권 정보가 든 서버는 일반 업무망과 나누고 접근 기록을 따로 남깁니다.
- **통지 지연:** 2월 공격 뒤 개인정보 확인이 10월에야 나왔습니다. 랜섬웨어 대응 초기에 반출 범위 분석을 함께 돌립니다.

## 참고 자료

- Advantest, Advantest Responds to Cybersecurity Incident (2026.2.19): https://www.advantest.com/en/news/2026/20260219.html
- SecurityWeek, Advantest Discloses Data Breach Months After Ransomware Attack (2026.10): https://www.securityweek.com/advantest-discloses-data-breach-months-after-ransomware-attack/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
