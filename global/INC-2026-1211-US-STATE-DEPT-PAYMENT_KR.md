# [사고 기록] 미국 국무부 (해외 근무자 지급 시스템, 미국)

> 한 줄 요약: 외교관 주거비·학비·급여 지급 시스템 침해. 취약점 악용(패치 완료), 상세 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1211-US-STATE-DEPT-PAYMENT |
| 대상 | 미국 국무부 (해외 근무자 지급 시스템, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.11 |
| 유형 | 시스템 침해 |
| 피해 | 외교관 주거비·학비·급여 지급 시스템 침해 |
| 원인 | 취약점 악용(패치 완료), 상세 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 국무부의 해외 근무자용 비기밀 지급 시스템이 침해됐다고 NBC News가 소식통을 인용해 보도했습니다 [보도].
- 한 당국자는 악용된 취약점을 패치했다고 밝혔습니다 [보도].

## 2. 공격 기법

- 해외 근무 외교관·직원의 주거비·학비·급여 지급에 쓰는 비기밀 결제 시스템이 침해됐습니다. [보도] ([SecurityWeek, In Other News: Cyber Command Hack, Celebrity Passports Exposed, Chinese Car Ban (2026.12)](https://www.securityweek.com/in-other-news-cyber-command-hack-celebrity-passports-exposed-chinese-car-ban/))
- 악용된 취약점은 패치됐고 다른 연방기관이 대응을 돕고 있다고 당국자가 밝혔습니다. 취약점 종류와 유출 범위는 미공개입니다. [보도] ([SecurityWeek, In Other News: Cyber Command Hack, Celebrity Passports Exposed, Chinese Car Ban (2026.12)](https://www.securityweek.com/in-other-news-cyber-command-hack-celebrity-passports-exposed-chinese-car-ban/))
- NBC 원보도는 열지 못했습니다(사이트 접근 제한). 찾아본 곳: SecurityWeek 주간 정리. [보도] ([SecurityWeek, In Other News: Cyber Command Hack, Celebrity Passports Exposed, Chinese Car Ban (2026.12)](https://www.securityweek.com/in-other-news-cyber-command-hack-celebrity-passports-exposed-chinese-car-ban/))

## 3. 재발 방지 점검 포인트

- **지급 시스템 패치:** 지급 시스템의 외부 노출 구간 패치 상태를 점검합니다. (추정 경로 기준)
- **지급 통제:** 지급 계좌 변경·대량 지급 요청에 추가 승인을 걸어 침해 때 금전 피해를 줄입니다.

## 참고 자료

- SecurityWeek, In Other News: Cyber Command Hack, Celebrity Passports Exposed, Chinese Car Ban (2026.12.11): https://www.securityweek.com/in-other-news-cyber-command-hack-celebrity-passports-exposed-chinese-car-ban/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
