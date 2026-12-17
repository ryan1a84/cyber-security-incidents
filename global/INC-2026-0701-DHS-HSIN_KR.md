# [사고 기록] 미 국토안보부 정보공유망 (DHS HSIN, 미국)

> 한 줄 요약: 월드컵 경비에도 쓰이는 미 국토안보부 비밀 아닌 정보공유망 HSIN 침해. 5~6월 서버 침입 보도.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0701-DHS-HSIN |
| 대상 | 미 국토안보부 정보공유망 (DHS HSIN, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.1 |
| 유형 | 정보 유출 |
| 피해 | 정보공유망 서버 침해, 유출 범위 미공개 |
| 원인 | 레거시 정보공유 환경 약점 악용, 상세 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미 국토안보부(DHS)가 "특정 비밀 아닌 레거시 정보공유 환경"에 사이버 사고가 있었다고 확인했습니다 [공식].
- HSIN은 연방·지방 기관이 대형 행사와 재난 대응 정보를 나누는 망으로, 미국에서 열리는 월드컵 경비에도 쓰이고 있습니다.
- 공개일 7.1은 CM-Alliance 7월 정리 기준입니다.

## 2. 공격 기법

- DHS는 영향받은 시스템을 격리하고 약점을 막는 조치를 했으며 포렌식 조사를 진행 중이라고 밝혔습니다. [공식] ([TechCrunch, US government says it got hacked again (2026.07)](https://techcrunch.com/2026/07/02/us-government-says-it-got-hacked-again/))
- Nextgov 보도를 인용해 공격자가 5월 말~6월 초 HSIN 서버에 침입했다고 전했습니다. [보도] ([TechCrunch, US government says it got hacked again (2026.07)](https://techcrunch.com/2026/07/02/us-government-says-it-got-hacked-again/))
- 무엇이 얼마나 빠져나갔는지, 공격자가 누구인지는 공개되지 않았습니다. [보도] ([TechCrunch, US government says it got hacked again (2026.07)](https://techcrunch.com/2026/07/02/us-government-says-it-got-hacked-again/))
- 찾아본 곳: TechCrunch, CM-Alliance 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 운영 중인 레거시 정보공유 시스템의 패치 상태와 외부 노출 범위부터 점검합니다.
- **탐지:** 침입부터 공개까지 한 달가량 걸린 만큼 레거시 서버도 로그를 중앙에서 모아 봅니다.

## 참고 자료

- TechCrunch, US government says it got hacked again (2026.7.2): https://techcrunch.com/2026/07/02/us-government-says-it-got-hacked-again/
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
