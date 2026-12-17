# [사고 기록] Signal·WhatsApp 계정 탈취 피싱 캠페인 (여러 나라)

> 한 줄 요약: 러시아 연계 조직이 가짜 보안 챗봇·QR로 정부·언론인 메신저 계정을 탈취. 네덜란드 정보기관 경보.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0309-SIGNAL-ACCOUNT-PHISHING |
| 대상 | Signal·WhatsApp 계정 탈취 피싱 캠페인 (여러 나라) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.9 |
| 유형 | 계정 탈취 캠페인 |
| 피해 | 정부·군·언론인 Signal 계정 탈취, 대화 열람·사칭 |
| 원인 | 가짜 지원 챗봇으로 SMS 인증코드·PIN 탈취, 기기 연결 QR 악용 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 네덜란드 정보기관 AIVD·MIVD가 3월 9일 Signal·WhatsApp 계정 탈취 공격 경보를 냈고, 정부 직원이 표적이 됐다고 확인했습니다 [공식].
- Signal은 정부 관계자·언론인 계정이 피싱으로 탈취됐지만 암호화와 인프라는 뚫리지 않았다고 밝혔습니다 [공식].

## 2. 공격 기법

- 공격자는 "Signal 보안 지원 챗봇"을 사칭해 이상 활동이 있다며 SMS 인증코드와 Signal PIN을 받아 내고 자기 기기에 계정을 다시 등록했습니다. [공식] ([BleepingComputer, Dutch govt warns of Signal, WhatsApp account hijacking attacks (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-govt-warns-of-signal-whatsapp-account-hijacking-attacks/))
- 그룹·연락처 초대로 위장한 QR 코드·링크로 공격자 기기를 피해자 계정에 연결해 대화를 실시간으로 엿봤고, 피해자는 계속 쓸 수 있어 알아채기 어려웠습니다. [공식] ([BleepingComputer, Dutch govt warns of Signal, WhatsApp account hijacking attacks (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-govt-warns-of-signal-whatsapp-account-hijacking-attacks/))
- 보도는 러시아 국가 배후 조직의 소행으로 연결했으나 구체 조직명은 밝히지 않았습니다. [보도] ([BleepingComputer, Dutch govt warns of Signal, WhatsApp account hijacking attacks (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-govt-warns-of-signal-whatsapp-account-hijacking-attacks/))

## 3. 재발 방지 점검 포인트

- **인증코드·PIN 사칭:** 메신저 운영사는 인증코드·PIN을 묻지 않는다는 점을 공무원·기자 교육에 넣고, 등록 잠금(registration lock)을 켭니다.
- **연결된 기기 점검:** 업무용 메신저 계정의 연결 기기 목록을 주기적으로 확인하고 모르는 기기는 지웁니다.

## 참고 자료

- BleepingComputer, Dutch govt warns of Signal, WhatsApp account hijacking attacks (2026.3.9): https://www.bleepingcomputer.com/news/security/dutch-govt-warns-of-signal-whatsapp-account-hijacking-attacks/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
