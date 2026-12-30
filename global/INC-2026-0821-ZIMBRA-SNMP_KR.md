# [사고 기록] Zimbra 메일 서버 SNMP 취약점 CVE-2026-73570 대량 악용 (여러 나라)

> 한 줄 요약: Zimbra 서버 274대 장악, 미패치 8,200대 이상. SNMP 알림 명령 주입(무인증 RCE) 미패치.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0821-ZIMBRA-SNMP |
| 대상 | Zimbra 메일 서버 SNMP 취약점 CVE-2026-73570 대량 악용 (여러 나라) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 8.17 |
| 유형 | 취약점 대량 악용 |
| 피해 | Zimbra 서버 274대 장악, 미패치 8,200대 이상 |
| 원인 | SNMP 알림 명령 주입(무인증 RCE) 미패치 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- Zimbra Collaboration Suite SNMP 구성요소의 명령 주입 취약점(CVE-2026-73570)이 실제 공격에 쓰였습니다. CISA가 8월 21일 KEV에 올렸고, Shadowserver는 22일 스캔에서 274대 침해를 확인했습니다 [공식][보도].

## 2. 공격 기법

- SNMP 알림이 켜진 설치에서 무인증 원격 코드 실행이 되는 명령 주입 취약점이며, 7월 20일 10.1.20 패치가 나왔습니다. [보도] ([BleepingComputer, Hackers breached over 270 Zimbra servers in ongoing attacks (2026.08)](https://www.bleepingcomputer.com/news/security/hackers-breached-over-270-zimbra-servers-in-ongoing-attacks/))
- CERT Polska가 8월 17일 실제 악용을 먼저 경고했고, CISA는 8월 21일 KEV에 추가해 연방기관에 24일까지 패치를 지시했습니다. [공식] ([CERT Polska, Zimbra Collaboration Suite 악용 경고 (2026.8.17)](https://moje.cert.pl/komunikaty/2026/145/aktywnie-wykorzystywana-podatnosc-w-zimbra-collaboration-suite/))
- 공격자는 zimbra 사용자 권한으로 명령을 실행해 웹셸 설치·메일 탈취·지속성 확보가 가능하며, Jetty webapps·/tmp의 JSP 파일과 서비스 상태 변경 로그가 흔적입니다. [보도] ([Cyber Security News, Zimbra Collaboration Suite Vulnerability Actively Exploited in the Wild (2026.08)](https://cybersecuritynews.com/zimbra-collaboration-suite-vulnerability-exploited/))
- 8월 22일 기준 침해 274대, 미패치 노출 8,200대 이상이 집계됐습니다. [보도] ([BleepingComputer, Hackers breached over 270 Zimbra servers in ongoing attacks (2026.08)](https://www.bleepingcomputer.com/news/security/hackers-breached-over-270-zimbra-servers-in-ongoing-attacks/))

## 3. 재발 방지 점검 포인트

- **패치:** Zimbra를 10.1.20 이상으로 올리고, 쓰지 않으면 SNMP 알림(snmp_notify)을 끕니다.
- **흔적 점검:** 최근 30일 zimbra 계정이 만든 JSP·/tmp 파일과 zimbra.log 서비스 재시작 기록을 확인합니다.
- **피해 줄이기:** 메일 서버 침해 시 메일함·서명 키 유출을 전제로 키 교체 절차를 둡니다.

## 참고 자료

- BleepingComputer, Hackers breached over 270 Zimbra servers in ongoing attacks (2026.08.25): https://www.bleepingcomputer.com/news/security/hackers-breached-over-270-zimbra-servers-in-ongoing-attacks/
- Cyber Security News, Zimbra Collaboration Suite Vulnerability Actively Exploited in the Wild (2026.08.24): https://cybersecuritynews.com/zimbra-collaboration-suite-vulnerability-exploited/
- CERT Polska, Zimbra Collaboration Suite 악용 경고 (2026.8.17): https://moje.cert.pl/komunikaty/2026/145/aktywnie-wykorzystywana-podatnosc-w-zimbra-collaboration-suite/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
