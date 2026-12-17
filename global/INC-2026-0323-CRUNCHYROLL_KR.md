# [사고 기록] Crunchyroll (미국)

> 한 줄 요약: 애니 스트리밍 고객지원 티켓 유출. 위탁 BPO(Telus) 상담원 계정으로 Zendesk에 들어왔다는 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0323-CRUNCHYROLL |
| 대상 | Crunchyroll (미국) |
| 구분 | 해외 |
| 발생일 | 3.12 |
| 공개일 | 3.23 |
| 유형 | 정보 유출 |
| 피해 | 고객지원 티켓 유출 확인, 800만 건·이메일 680만 개 주장 |
| 원인 | 위탁 상담원 PC 악성코드로 Okta SSO 탈취(주장) |
| 피해 규모 | 중간 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 (추정) |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 소니 계열 애니메이션 스트리밍 Crunchyroll이 3월 23일 해커 주장을 조사 중이며 유출 정보는 "주로 고객지원 티켓 데이터"라고 밝혔습니다 [공식].
- 공격자는 티켓 약 800만 건, 고유 이메일 680만 개를 빼냈다며 500만 달러를 요구했다고 주장했습니다 [주장].
- 규모는 주장뿐이라 한 단계 낮춰 '중간'으로 적었습니다. 고객지원 위탁사 Telus Digital은 같은 달 별도 침해를 확인했습니다 [추정].

## 2. 공격 기법

- 회사는 정보가 주로 고객지원 티켓 데이터에 한정되고, 지속 접근 흔적은 없다고 밝혔습니다. [공식] ([BleepingComputer, Crunchyroll probes breach after hacker claims to steal 6.8M users' data (2026.3)](https://www.bleepingcomputer.com/news/security/crunchyroll-probes-breach-after-hacker-claims-to-steal-68m-users-data/))
- 공격자는 고객지원을 맡은 BPO 업체 Telus 직원 PC에 악성코드를 심어 그 상담원의 Okta SSO 계정을 손에 넣었다고 주장했습니다. [주장] ([BleepingComputer, Crunchyroll probes breach after hacker claims to steal 6.8M users' data (2026.3)](https://www.bleepingcomputer.com/news/security/crunchyroll-probes-breach-after-hacker-claims-to-steal-68m-users-data/))
- 그 계정으로 Zendesk·Slack·Google Workspace 메일 등에 접근했고, 3월 12일 침투해 24시간 뒤 접근이 끊겼다고 주장했습니다. [주장] ([BleepingComputer, Crunchyroll probes breach after hacker claims to steal 6.8M users' data (2026.3)](https://www.bleepingcomputer.com/news/security/crunchyroll-probes-breach-after-hacker-claims-to-steal-68m-users-data/))

## 3. 재발 방지 점검 포인트

- **위탁 상담원 계정:** BPO 상담원 SSO는 회사 관리 단말에서만 로그인되게 하고, 세션 시간을 짧게 둡니다 (추정 경로 기준).
- **티켓 대량 조회:** 상담원 한 명이 평소보다 많은 티켓을 내보내면 바로 막습니다.
- **티켓 데이터 최소화:** 고객지원 티켓에 남는 개인정보를 가리고 오래된 티켓은 지웁니다.

## 참고 자료

- BleepingComputer, Crunchyroll probes breach after hacker claims to steal 6.8M users' data (2026.3.23): https://www.bleepingcomputer.com/news/security/crunchyroll-probes-breach-after-hacker-claims-to-steal-68m-users-data/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
