# [사고 기록] Zyxel GS1900 스위치 제로데이 (48개국)

> 한 줄 요약: GS1900 스위치 약 1천 대 장악(48개국). 인증 없는 범위 밖 쓰기 제로데이로 6월 패치 우회.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1103-ZYXEL-GS1900-ZERODAY |
| 대상 | Zyxel GS1900 스위치 제로데이 (48개국) |
| 구분 | 해외 |
| 발생일 | 8.17 |
| 공개일 | 11.3 |
| 유형 | 취약점 대량 악용 |
| 피해 | GS1900 스위치 약 1천 대 장악(48개국) |
| 원인 | 인증 없는 범위 밖 쓰기 제로데이, 6월 패치 우회 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- Zyxel이 11월 3일 GS1900 스위치 10개 모델의 인증 없는 명령 실행 취약점(CVE-2026-107441) 권고를 냈습니다. 수정 펌웨어는 10월 하순 배포됐습니다 [보도].
- 8월 중순부터 48개국 장비 약 1천 대(GreyNoise 집계 996대)가 장악됐습니다 [보도].
- GreyNoise는 9월 이 공격을 6월 패치된 CVE-2026-7273 악용으로 경고했지만, Binarly는 별개 제로데이였다고 밝혔습니다 [보도].

## 2. 공격 기법

- 웹 관리 화면 CGI의 범위 밖 쓰기 취약점으로, 조작한 HTTP 요청만으로 인증 없이 OS 명령을 실행합니다. [보도] ([BleepingComputer, Zyxel fixes zero-day exploited to hack nearly 1,000 network switches (2026.11.4)](https://www.bleepingcomputer.com/news/security/zyxel-fixes-zero-day-exploited-to-hack-nearly-1-000-network-switches/))
- 공격자는 파라미터 카운터를 검증 전에 망가뜨려 6월 CVE-2026-7273 패치를 우회했습니다. Binarly는 9월 28일 패치된 펌웨어 10종 모두에서 공격이 통하는 것을 확인했습니다. [보도] ([BleepingComputer, Zyxel fixes zero-day exploited to hack nearly 1,000 network switches (2026.11.4)](https://www.bleepingcomputer.com/news/security/zyxel-fixes-zero-day-exploited-to-hack-nearly-1-000-network-switches/))
- 장악한 장비에는 Jitterly·Sixzut 악성코드 변종을 심었습니다. [보도] ([SecurityWeek, Zyxel Switch Hacks Blamed on Patched Flaw Actually Exploited a Zero-Day (2026.11.5)](https://www.securityweek.com/zyxel-switch-hacks-blamed-on-patched-flaw-actually-exploited-a-zero-day/))
- GreyNoise가 확인한 피해 996대 중 564대는 비밀번호가 공장 초기값 그대로였습니다. 침투 자체는 인증이 필요 없는 취약점으로 이뤄졌습니다. [보도] ([GreyNoise, Open Season on Kapibala (2026.9.21)](https://www.greynoise.io/blog/open-season-on-kapibala-attacker-steals-government-records-wordpress-exploitation))
- 공격 주체는 중국어권 그룹(Kapibala)으로 추정되며 GreyNoise는 Red Heron 캠페인과 연결했습니다. [보도] ([BleepingComputer, Zyxel fixes zero-day exploited to hack nearly 1,000 network switches (2026.11.4)](https://www.bleepingcomputer.com/news/security/zyxel-fixes-zero-day-exploited-to-hack-nearly-1-000-network-switches/))

## 3. 재발 방지 점검 포인트

- **스위치 관리 화면:** 관리 웹 인터페이스를 인터넷과 사용자망에서 떼고 관리망에서만 열며, 초기 비밀번호를 바꿉니다.
- **패치 검증:** 패치 뒤에도 우회 보고를 추적하고, 이미 뚫린 장비는 침해 흔적을 따로 점검합니다.
- **장비 감시:** 스위치 설정 변경과 외부로 나가는 비정상 통신을 수집해 봅니다.

## 참고 자료

- BleepingComputer, Zyxel fixes zero-day exploited to hack nearly 1,000 network switches (2026.11.4): https://www.bleepingcomputer.com/news/security/zyxel-fixes-zero-day-exploited-to-hack-nearly-1-000-network-switches/
- SecurityWeek, Zyxel Switch Hacks Blamed on Patched Flaw Actually Exploited a Zero-Day (2026.11.5): https://www.securityweek.com/zyxel-switch-hacks-blamed-on-patched-flaw-actually-exploited-a-zero-day/
- GreyNoise, Open Season on Kapibala (2026.9.21): https://www.greynoise.io/blog/open-season-on-kapibala-attacker-steals-government-records-wordpress-exploitation

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
