# [사고 기록] 와이오밍주 정부 웹 서버 (미국)

> 한 줄 요약: 주 정부 웹사이트 중단, 주민·공무원 개인정보 도난(인원 미공개). AI 자동화 도구로 웹 애플리케이션·서버 취약점 탐색·악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1220-WYOMING-STATE-SERVERS |
| 대상 | 와이오밍주 정부 웹 서버 (미국) |
| 구분 | 해외 |
| 발생일 | 12.20 |
| 공개일 | 12.20 |
| 유형 | 무단 접근 |
| 피해 | 주 정부 웹사이트 중단, 주민·공무원 개인정보 도난(인원 미공개) |
| 원인 | AI 자동화 도구로 웹 애플리케이션·서버 취약점 탐색·악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 와이오밍주는 12월 20일 새벽 주 정부 웹 서버에서 비인가 활동을 탐지하고 해당 서버를 격리해 내렸습니다. [보도]
- 주지사 웹사이트와 국무장관실 온라인 서비스 일부가 중단됐습니다. 개인정보 접근 여부는 조사 중이며 유출 정황은 확인되지 않았습니다. [보도]
- 서버와 애플리케이션은 개별 점검과 조치를 통과한 것부터 단계적으로 복구합니다. [보도]
- 12.25: 또 공격받았습니다. 주민·주 공무원 개인정보 도난은 대부분 이때 일어났습니다. 인원은 미공개입니다. 급여·퇴직연금 정보는 빠진 것으로 봅니다. [보도]
- 12.28: 주지사가 비상사태를 선포했습니다. 12월에만 네 번째 사고이고 주 방위군 5명과 CISA가 돕고 있습니다. 랜섬웨어는 없었습니다. [보도]

## 2. 공격 기법

- 주 정보기술국은 초기 포렌식 결과 공격자가 AI를 이용한 자동화 도구로 주 시스템의 웹 애플리케이션과 서버 약점을 찾아 악용했다고 밝혔습니다. [보도] ([StateScoop, Wyoming links weekend cyberattack to AI-assisted exploitation of server vulnerabilities (2026.12)](https://statescoop.com/wyoming-links-weekend-cyberattack-to-ai-assisted-exploitation-of-server-vulnerabilities/))
- 어떤 취약점이 쓰였는지는 공개되지 않았습니다. [보도] ([StateScoop, Wyoming links weekend cyberattack to AI-assisted exploitation of server vulnerabilities (2026.12)](https://statescoop.com/wyoming-links-weekend-cyberattack-to-ai-assisted-exploitation-of-server-vulnerabilities/))
- 찾아본 곳: StateScoop, DysruptionHub.

## 3. 재발 방지 점검 포인트

- **외부 노출 서버 패치:** 인터넷에 열린 웹 서버와 애플리케이션은 공개된 취약점을 몇 시간에서 하루 안에 막을 수 있도록 긴급 패치 절차를 둡니다.
- **자동 스캔 차단:** WAF와 요청 속도 제한으로 짧은 시간에 쏟아지는 취약점 탐색을 걸러 냅니다.

## 참고 자료

- StateScoop, Wyoming links weekend cyberattack to AI-assisted exploitation of server vulnerabilities (2026.12.22): https://statescoop.com/wyoming-links-weekend-cyberattack-to-ai-assisted-exploitation-of-server-vulnerabilities/
- DysruptionHub, Wyoming takes state websites offline after cyberattack (2026.12.20): https://dysruptionhub.com/wyoming-state-government-cyberattack/
- DysruptionHub, 와이오밍주 비상사태 선포 (2026.12.28): https://dysruptionhub.com/wyoming-declares-state-of-emergency-after-cyberattacks/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
