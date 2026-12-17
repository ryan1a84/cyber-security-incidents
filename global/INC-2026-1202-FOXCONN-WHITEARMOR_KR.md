# [사고 기록] Foxconn (훙하이정밀, 대만)

> 한 줄 요약: 일부 서버 침해, 채용·협력사 자료 탈취 주장. 서버 보안 취약점 악용 추정, 상세 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1202-FOXCONN-WHITEARMOR |
| 대상 | Foxconn (훙하이정밀, 대만) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.2 |
| 유형 | 정보 유출 |
| 피해 | 일부 서버 침해, 채용·협력사 자료 탈취 주장 |
| 원인 | 서버 보안 취약점 악용 추정, 상세 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Foxconn이 12월 2일 공시로 일부 시스템 서버 침해를 확인했습니다 [공식].
- 갈취 조직 WhiteArmor가 55GB 탈취를 주장하며 1,500만 달러를 요구했습니다 [주장]. 5월 북미 공장 사고와는 다른 건입니다.

## 2. 공격 기법

- 12월 2일 공시에서 침해된 서버를 보호 조치하고 관련 보안 취약점을 패치했다고 밝혔고, 영업·재무 영향은 없다고 했습니다. [공식] ([SecurityWeek, Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt (2026.12)](https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/))
- 어떤 취약점인지, 데이터가 나갔는지는 밝히지 않았습니다. [보도] ([SecurityWeek, Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt (2026.12)](https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/))
- WhiteArmor는 11월 29일 유출 사이트에 올려 채용 지원자 20만여 건, 협력사 2만여 건, 공장 출입 기록 23.6만여 건을 주장하고 비트코인 1,500만 달러를 요구했습니다. [주장] ([SecurityWeek, Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt (2026.12)](https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/))
- SecurityWeek는 샘플이 실제 임직원·채용 자료로 보인다고 했지만 탈취를 독자 확인하지는 못했습니다. [보도] ([SecurityWeek, Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt (2026.12)](https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/))

## 3. 재발 방지 점검 포인트

- **취약 서버:** 외부 노출 서버의 패치 상태를 정기 점검하고 긴급 패치 기한을 정합니다. (추정 경로 기준)
- **채용·출입 데이터:** 채용 지원자·공장 출입 기록에 보존 기한을 두고 대량 반출을 탐지합니다.

## 참고 자료

- SecurityWeek, Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt (2026.12.3): https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/
- Privacy Guides, Data Breach Roundup (Nov 27 - Dec 3, 2026) (2026.12.4): https://www.privacyguides.org/news/2026/12/04/data-breach-roundup-nov-27-dec-3-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
