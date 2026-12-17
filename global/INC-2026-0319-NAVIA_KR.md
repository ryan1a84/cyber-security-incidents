# [사고 기록] Navia Benefit Solutions (미국)

> 한 줄 요약: 복리후생 위탁사에서 약 270만 명 SSN 유출. API 요청 값만 바꿔 남의 기록을 조회(BOLA).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0319-NAVIA |
| 대상 | Navia Benefit Solutions (미국) |
| 구분 | 해외 |
| 발생일 | 2025.12.22 |
| 공개일 | 3.19 |
| 유형 | 정보 유출 |
| 피해 | 약 270만 명 SSN·생년월일·복리후생 가입 정보 |
| 원인 | API 객체 단위 인가 결함(BOLA) 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 1만 곳 넘는 고용주의 복리후생(HRA·FSA·COBRA)을 대행하는 Navia가 약 270만 명 정보 유출을 알렸습니다 [공식].
- 2025년 12월 22일부터 2026년 1월 15일까지 무단 접근이 이어졌고, 1월 23일 이상 징후를 알아챘습니다 [공식].
- 고객사 HackerOne도 직원 287명 피해를 별도로 신고했습니다. 공개일은 첫 보도(3.19) 기준이며 회사 공지일은 확인하지 못했습니다 [추정].

## 2. 공격 기법

- 미확인 공격자가 위 기간에 정보를 열람·반출했고, 항목은 이름·생년월일·SSN·연락처와 HRA·FSA·COBRA 가입 정보입니다. [공식] ([BleepingComputer, Navia discloses data breach impacting 2.7 million people (2026.3)](https://www.bleepingcomputer.com/news/security/navia-discloses-data-breach-impacting-27-million-people/))
- 고객사 HackerOne은 메인주 법무장관 신고에서 객체 단위 인가 결함(BOLA) 때문에 Navia 데이터에 접근됐다고 밝혔습니다. [공식] ([BleepingComputer, HackerOne discloses employee data breach after Navia hack (2026.3)](https://www.bleepingcomputer.com/news/security/hackerone-discloses-employee-data-breach-after-navia-hack/))
- 요청 매개변수(식별자)를 바꾸면 다른 사용자 기록이 조회되는 구조였던 것으로 보입니다. [추정] ([BleepingComputer, HackerOne discloses employee data breach after Navia hack (2026.3)](https://www.bleepingcomputer.com/news/security/hackerone-discloses-employee-data-breach-after-navia-hack/))

## 3. 재발 방지 점검 포인트

- **API 인가 검사:** 모든 조회 API에서 요청한 객체가 로그인한 사용자 소유인지 서버에서 확인합니다.
- **이상 조회 탐지:** 한 계정이 순차·대량으로 다른 식별자를 조회하면 차단하고 경보로 올립니다.
- **위탁사 점검:** 개인정보를 맡긴 복리후생·급여 위탁사의 API 보안 점검 결과를 계약 조건으로 받습니다.

## 참고 자료

- BleepingComputer, Navia discloses data breach impacting 2.7 million people (2026.3.19): https://www.bleepingcomputer.com/news/security/navia-discloses-data-breach-impacting-27-million-people/
- BleepingComputer, HackerOne discloses employee data breach after Navia hack (2026.3.24): https://www.bleepingcomputer.com/news/security/hackerone-discloses-employee-data-breach-after-navia-hack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
