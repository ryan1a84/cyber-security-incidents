# [사고 기록] 스위스 연방 정보통신청 BIT (SharePoint 서버, 스위스)

> 한 줄 요약: 연방정부 SharePoint 서버 침해로 약 200개 계정 자격증명 탈취. 외부 접속 차단 후 서버 재설치.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0806-SWISS-BIT-SHAREPOINT |
| 대상 | 스위스 연방 정보통신청 BIT (SharePoint 서버, 스위스) |
| 구분 | 해외 |
| 발생일 | 7.28 |
| 공개일 | 8.6 |
| 유형 | 취약점 악용 |
| 피해 | 약 200개 계정 자격증명 탈취 |
| 원인 | 7월 패치된 SharePoint 취약점 악용 추정 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 스위스 연방 정보통신청(BIT)이 운영하는 SharePoint 서버가 뚫려 약 200개 계정의 로그인 정보가 털렸습니다 [공식].
- 자격증명 외 데이터 유출 흔적은 아직 없고, 기밀·민감 개인정보는 원래 이 플랫폼에 올릴 수 없다고 했습니다 [공식].

## 2. 공격 기법

- 7월 28일 SharePoint 서버의 이상 동작을 발견했고, 7월 31일 여러 계정의 자격증명이 털린 것을 확인했습니다. [공식] ([BleepingComputer, 스위스 정부 SharePoint 침해로 200개 계정 탈취 (2026.8)](https://www.bleepingcomputer.com/news/security/swiss-government-sharepoint-breach-compromised-200-accounts/))
- BIT는 마이크로소프트 2026년 7월 정기 패치로 고쳐진 SharePoint 취약점이 쓰였다고 봅니다. [공식] ([BleepingComputer, 스위스 정부 SharePoint 침해로 200개 계정 탈취 (2026.8)](https://www.bleepingcomputer.com/news/security/swiss-government-sharepoint-breach-compromised-200-accounts/))
- 후보로 실제 악용 중인 권한 상승 CVE-2026-56164와 원격 코드 실행 CVE-2026-50522가 거론되지만 어느 쪽인지는 확인되지 않았습니다. [보도] ([BleepingComputer, 스위스 정부 SharePoint 침해로 200개 계정 탈취 (2026.8)](https://www.bleepingcomputer.com/news/security/swiss-government-sharepoint-breach-compromised-200-accounts/))
- 외부 접속 차단, 패치, 비밀번호 초기화 후 서버를 다시 설치했고, 연방사이버보안청·마이크로소프트와 조사 중입니다. [공식] ([BleepingComputer, 스위스 정부 SharePoint 침해로 200개 계정 탈취 (2026.8)](https://www.bleepingcomputer.com/news/security/swiss-government-sharepoint-breach-compromised-200-accounts/))

## 3. 재발 방지 점검 포인트

- **SharePoint:** 외부에 열린 온프레미스 SharePoint는 정기 패치를 바로 적용하고, 적용 전엔 외부 접근을 막습니다. (추정 경로 기준)
- **더 일찍 잡기:** 패치 공개 직후 웹셸·machine key 탈취 흔적을 따로 찾습니다.
- **피해 줄이기:** 침해된 서버는 패치만 하지 말고 재설치하고 관련 계정 비밀번호를 모두 바꿉니다.

## 참고 자료

- BleepingComputer, Swiss government SharePoint breach compromised 200 accounts (2026.8.6): https://www.bleepingcomputer.com/news/security/swiss-government-sharepoint-breach-compromised-200-accounts/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
