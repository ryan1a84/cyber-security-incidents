# [사고 기록] SBC Medical Group (미용 의료, 일본)

> 한 줄 요약: 약 162만 명 고객·환자, 직원 약 2만 건. 웹사이트 시스템 DB 무단 접근, 예약 플랫폼 관리자 계정 도용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1118-SBC-MEDICAL |
| 대상 | SBC Medical Group (미용 의료, 일본) |
| 구분 | 해외 |
| 발생일 | 미공개 (11.16 발견) |
| 공개일 | 11.18 |
| 유형 | 정보 유출 |
| 피해 | 약 162만 명 고객·환자, 직원 약 2만 건 |
| 원인 | 웹사이트 시스템 DB 무단 접근, 예약 플랫폼 관리자 계정 도용 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 나스닥 상장 일본 미용 의료 그룹 SBC Medical Group이 11월 18일 SEC 8-K로 고객 정보 반출을 확인했습니다 [공식].
- 약 162만 명의 고객·환자 정보와 직원 계정 약 2만 건, 직원 459명의 계좌·세금 정보가 영향을 받았습니다 [보도].

## 2. 공격 기법

- 일본 자회사가 운영하는 웹사이트 시스템 DB에 무단 접근이 있었고 11월 16일 발견했습니다. [공식] ([BleepingComputer, Hackers steal data of 1.6 million SBC Medical Group customers (2026.11)](https://www.bleepingcomputer.com/news/security/hackers-steal-data-of-16-million-sbc-medical-group-customers/))
- 같은 날 56개 클리닉이 쓰는 외부 예약 플랫폼 Tribeau의 클리닉 관리자 계정 무단 접근도 보고됐습니다. [보도] ([BleepingComputer, Hackers steal data of 1.6 million SBC Medical Group customers (2026.11)](https://www.bleepingcomputer.com/news/security/hackers-steal-data-of-16-million-sbc-medical-group-customers/))
- 침투 방법과 전체 범위는 조사 중이라고 했습니다. [공식] ([BleepingComputer, Hackers steal data of 1.6 million SBC Medical Group customers (2026.11)](https://www.bleepingcomputer.com/news/security/hackers-steal-data-of-16-million-sbc-medical-group-customers/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 회원 DB에 닿는 웹 시스템 경로와 DB 계정 권한부터 점검합니다.
- **외부 예약 플랫폼:** 클리닉 관리자 계정에 MFA를 걸고 공용 계정을 없앱니다.
- **시술 정보:** 시술명·이미지 파일명 등 민감 정보를 회원 DB와 분리합니다.

## 참고 자료

- BleepingComputer, Hackers steal data of 1.6 million SBC Medical Group customers (2026.11.19): https://www.bleepingcomputer.com/news/security/hackers-steal-data-of-16-million-sbc-medical-group-customers/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
