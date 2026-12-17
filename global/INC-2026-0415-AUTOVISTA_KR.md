# [사고 기록] Autovista Group (자동차 데이터, 영국)

> 한 줄 요약: 랜섬웨어로 유럽·호주 자동차 데이터 서비스 중단. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0415-AUTOVISTA |
| 대상 | Autovista Group (자동차 데이터, 영국) |
| 구분 | 해외 |
| 발생일 | 4.11 |
| 공개일 | 4.15 |
| 유형 | 랜섬웨어 |
| 피해 | 유럽·호주 잔존가치·TCO 서비스 중단 |
| 원인 | 랜섬웨어 감염, 침투 경로 조사 중 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- JD Power 계열 자동차 데이터 업체 Autovista(Eurotax·Glass's·Schwacke 등)가 랜섬웨어 감염으로 유럽·호주 시스템이 멈췄다고 밝혔습니다 [공식]. 잔존가치·총소유비용(TCO) 도구를 쓰는 자동차 업계 고객이 영향을 받았습니다 [보도].

## 2. 공격 기법

- 4월 11일 공격 뒤 서비스 장애가 이어졌습니다. [보도] ([Comparitech, Ransomware roundup: April 2026 (2026.4 정리)](https://comparitech.com/news/ransomware-roundup-april-2026))
- 회사는 웹사이트 공지로 랜섬웨어 감염을 확인하고 외부 전문가를 불러 차단 중이라고 밝혔습니다. 일부 직원은 메일을 쓰지 못했습니다. [공식] ([The Register, Automotive data biz Autovista blames ransomware for service disruption (2026.4.15)](https://www.theregister.com/2026/04/15/automotive_data_biz_autovista_ransomware/))
- 일부 고객사는 Autovista 계열사 메일을 모두 차단하고 첨부·실행 파일을 지우라고 직원들에게 알렸습니다. [보도] ([The Register, Automotive data biz Autovista blames ransomware for service disruption (2026.4.15)](https://www.theregister.com/2026/04/15/automotive_data_biz_autovista_ransomware/))
- 회사는 침투 경로를 아직 모른다고 했고, 공격 그룹 주장도 없었습니다. [공식] ([The Register, Automotive data biz Autovista blames ransomware for service disruption (2026.4.15)](https://www.theregister.com/2026/04/15/automotive_data_biz_autovista_ransomware/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: The Register, Comparitech 4월 랜섬웨어 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 노출 원격접속 장비와 관리자 계정부터 점검합니다.
- **고객 연락:** 메일이 끊겨도 고객에게 알릴 수 있는 별도 공지 채널을 준비합니다.

## 참고 자료

- The Register, Automotive data biz Autovista blames ransomware for service disruption (2026.4.15): https://www.theregister.com/2026/04/15/automotive_data_biz_autovista_ransomware/
- Comparitech, Ransomware roundup: April 2026 (2026.4 정리): https://comparitech.com/news/ransomware-roundup-april-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
