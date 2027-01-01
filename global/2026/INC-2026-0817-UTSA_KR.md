# [사고 기록] 텍사스대 샌안토니오 UTSA (미국)

> 한 줄 요약: 개강 직전 네트워크 경계에서 위협 활동 탐지. 시스템 일부 내리고 전원 비밀번호 초기화.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0817-UTSA |
| 대상 | 텍사스대 샌안토니오 UTSA (미국) |
| 구분 | 해외 |
| 발생일 | 8.15~8.16 |
| 공개일 | 8.17 |
| 유형 | 서비스 중단 |
| 피해 | 전화 등 일부 시스템 중단, 학생 약 4만 명 비밀번호 초기화 |
| 원인 | 네트워크 경계 위협 활동, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- UTSA는 주말 사이 학술 캠퍼스에서 위협 활동을 찾았다고 월요일(8.17) 공지했습니다 [공식].
- 학생 약 4만 명이 다니는 6개 캠퍼스에서 수강 등록·납부 시스템에 영향이 예상됐고, 납부 기한을 연장했습니다 [보도].
- 공격을 자처한 그룹은 없습니다 [보도].

## 2. 공격 기법

- 위협 활동은 대학 네트워크 경계에서 탐지돼 핵심 시스템에 닿기 전에 막았다고 했습니다. [공식] ([The Record, UTSA 사이버공격으로 시스템 일부 중단 (2026.8)](https://therecord.media/university-of-texas-forced-to-take-systems-offline-cyberattack-san-antonio))
- 전화 등 일부 시스템을 내리고 학생·교직원 전원 비밀번호를 초기화했습니다. [공식] ([The Record, UTSA 사이버공격으로 시스템 일부 중단 (2026.8)](https://therecord.media/university-of-texas-forced-to-take-systems-offline-cyberattack-san-antonio))
- CTO는 데이터 접근·반출 증거는 없다고 했습니다. [공식] ([The Record, UTSA 사이버공격으로 시스템 일부 중단 (2026.8)](https://therecord.media/university-of-texas-forced-to-take-systems-offline-cyberattack-san-antonio))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: The Record(대학 공지 인용), cm-alliance 8월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 대학 경계 장비(VPN·SSO 포털)와 계정 대량 로그인 시도부터 점검합니다.
- **피해 줄이기:** 개강·등록 기간처럼 바쁜 시기엔 비밀번호 일괄 초기화 절차와 헬프데스크 증원을 미리 준비합니다.

## 참고 자료

- The Record, University of Texas forced to take systems offline after cyberattack in San Antonio (2026.8.18): https://therecord.media/university-of-texas-forced-to-take-systems-offline-cyberattack-san-antonio

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
