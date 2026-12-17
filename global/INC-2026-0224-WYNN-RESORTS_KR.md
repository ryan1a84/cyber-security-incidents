# [사고 기록] Wynn Resorts (미국)

> 한 줄 요약: 직원 정보 탈취, SSN 포함 80만 건은 주장. ShinyHunters 탈취·협박, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0224-WYNN-RESORTS |
| 대상 | Wynn Resorts (미국) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.24 |
| 유형 | 정보 유출 |
| 피해 | 직원 정보 탈취, SSN 포함 80만 건은 주장 |
| 원인 | ShinyHunters 탈취·협박, 침투 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 카지노 리조트 운영사 Wynn Resorts가 제3자가 직원 데이터를 가져갔다고 확인했습니다 [공식]. ShinyHunters가 유출 사이트에 올렸다가 내렸고, 약 1.5백만 달러(22.34 BTC) 요구가 보도됐으며 회사는 '데이터를 지웠다는 말을 들었다'고만 했습니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- '권한 없는 제3자가 일부 직원 데이터를 취득했다'며 영업과 고객 서비스에는 영향이 없다고 밝혔습니다. [공식] ([SecurityWeek, Wynn Resorts Confirms Data Breach After Hackers Remove It From Leak Site (2026.2)](https://www.securityweek.com/wynn-resorts-confirms-data-breach-after-hackers-remove-it-from-leak-site/))
- ShinyHunters는 2월 20일 유출 사이트에 Wynn을 올리고 SSN을 포함한 80만 건 이상을 가졌다며 2월 24일을 시한으로 걸었습니다. [주장] ([SecurityWeek, Wynn Resorts Confirms Data Breach After Hackers Remove It From Leak Site (2026.2)](https://www.securityweek.com/wynn-resorts-confirms-data-breach-after-hackers-remove-it-from-leak-site/))
- The Register는 22.34 BTC(약 150만 달러) 요구를 보도했습니다. 회사는 지급 여부엔 답하지 않았고 '공격자가 데이터를 지웠다고 했다'고 밝혔습니다. [보도] ([SecurityWeek, Wynn Resorts Confirms Data Breach After Hackers Remove It From Leak Site (2026.2)](https://www.securityweek.com/wynn-resorts-confirms-data-breach-after-hackers-remove-it-from-leak-site/))
- SecurityWeek는 이 조직이 보이스피싱·SSO 계정 탈취를 자주 쓴다고 했지만 이번 건과 연결하지는 않았습니다. [추정] ([SecurityWeek, Wynn Resorts Confirms Data Breach After Hackers Remove It From Leak Site (2026.2)](https://www.securityweek.com/wynn-resorts-confirms-data-breach-after-hackers-remove-it-from-leak-site/))
- 찾아본 곳: SecurityWeek, CM-Alliance 2월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 인사 데이터가 있는 SaaS·SSO 계정의 헬프데스크 재설정 절차와 MFA 등록 변경을 먼저 점검합니다.
- **인사 데이터:** 직원 SSN 같은 식별번호는 조회 권한자를 줄이고 대량 내보내기를 감시합니다.

## 참고 자료

- SecurityWeek, Wynn Resorts Confirms Data Breach After Hackers Remove It From Leak Site (2026.2): https://www.securityweek.com/wynn-resorts-confirms-data-breach-after-hackers-remove-it-from-leak-site/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
