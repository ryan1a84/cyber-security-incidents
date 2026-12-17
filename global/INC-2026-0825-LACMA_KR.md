# [사고 기록] 로스앤젤레스 카운티 미술관 LACMA (미국)

> 한 줄 요약: 2025년 7월 침해를 1년 넘게 조사한 뒤 통지. SSN·의료 정보 포함 가능.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0825-LACMA |
| 대상 | 로스앤젤레스 카운티 미술관 LACMA (미국) |
| 구분 | 해외 |
| 발생일 | 2025.7.11 |
| 공개일 | 8.25 |
| 유형 | 정보 유출 |
| 피해 | 고객·직원 이름·SSN·신분증·의료·보험 정보 노출 가능성 |
| 원인 | 네트워크 침해, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- LACMA는 2025년 7월 침해로 고객·직원 정보가 노출됐을 수 있다고 2026년 8월 개별 통지했습니다 [공식].
- 피해 인원은 밝히지 않았고, 1년간 신원 도용 보호 서비스를 제공합니다 [공식].

## 2. 공격 기법

- 탐지 4일 전인 2025년 7월 11일부터 의심 활동이 있었고, 한 달 뒤 네트워크 침해를 확인했습니다. [공식] ([BleepingComputer, LACMA 작년 침해로 SSN·의료 정보 노출 (2026.8)](https://www.bleepingcomputer.com/news/security/lacma-data-breach-last-year-exposed-social-security-and-medical-data/))
- 노출 항목은 이름·생년월일·SSN·운전면허/신분증 번호·일부 계좌·카드 번호·건강보험·진료 정보입니다. [공식] ([BleepingComputer, LACMA 작년 침해로 SSN·의료 정보 노출 (2026.8)](https://www.bleepingcomputer.com/news/security/lacma-data-breach-last-year-exposed-social-security-and-medical-data/))
- 노출 데이터 1차 결과는 2026년 2월 말에야 나왔고 통지는 발견 후 1년이 넘어 나갔습니다. [보도] ([BleepingComputer, LACMA 작년 침해로 SSN·의료 정보 노출 (2026.8)](https://www.bleepingcomputer.com/news/security/lacma-data-breach-last-year-exposed-social-security-and-medical-data/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BleepingComputer(캘리포니아 법무장관 제출 통지문 인용), Privacy Guides 8월 넷째 주 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 문화기관도 직원·회원 SSN·의료 정보를 담은 파일 서버를 따로 묶어 접근 통제를 점검합니다.
- **피해 줄이기:** 침해 확인 후 노출 데이터 분석을 몇 달 단위로 끌지 않게 데이터 위치 목록을 평소에 관리합니다.

## 참고 자료

- BleepingComputer, LACMA data breach last year exposed Social Security and medical data (2026.8.25): https://www.bleepingcomputer.com/news/security/lacma-data-breach-last-year-exposed-social-security-and-medical-data/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
