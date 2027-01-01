# [사고 기록] 이리 카운티 (뉴욕주, 미국)

> 한 줄 요약: 서버 약 20대·회계 시스템 침입, 직원 5천 명 비밀번호 교체. AI 봇이 인터넷 전화 회선으로 내부망 침입.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-ERIE-COUNTY-NY |
| 대상 | 이리 카운티 (뉴욕주, 미국) |
| 구분 | 해외 |
| 발생일 | 12.19 |
| 공개일 | 12.21 |
| 유형 | 무단 접근 |
| 피해 | 서버 약 20대·회계 시스템 침입, 직원 5천 명 비밀번호 교체 |
| 원인 | AI 봇이 인터넷 전화 회선으로 내부망 침입 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 뉴욕주 이리 카운티는 12월 19일 토요일 새벽 AI 봇이 인터넷 전화 회선을 통해 내부망에 들어왔다고 12월 21일 밝혔습니다. [보도]
- 서버 약 300대 중 20대가 영향을 받았고 거의 모든 부서가 쓰는 회계·관리 소프트웨어가 접근됐습니다. 데이터 반출 여부는 확인 중입니다. [보도]
- 시스템 장악과 몸값 요구 전에 차단했고, 금요일 백업으로 월요일 아침까지 복구했습니다. 직원 5천 명의 비밀번호를 바꿨습니다. [보도]

## 2. 공격 기법

- 공격자는 전화 시스템 연결로 들어와 서기실 서버를 먼저 공격한 뒤 회계·관리 소프트웨어까지 이동했습니다. 카운티는 이후 전화 시스템을 패치했습니다. [보도] ([GovTech, AI Bot Infiltrates Internet Phone Lines in Erie County, N.Y. (2026.12)](https://www.govtech.com/security/ai-bot-infiltrates-internet-phone-lines-in-erie-county-n-y))
- 악용된 전화 시스템의 제품명과 취약점은 공개되지 않았습니다. [보도] ([GovTech, AI Bot Infiltrates Internet Phone Lines in Erie County, N.Y. (2026.12)](https://www.govtech.com/security/ai-bot-infiltrates-internet-phone-lines-in-erie-county-n-y))
- 찾아본 곳: GovTech.

## 3. 재발 방지 점검 포인트

- **인터넷 전화 분리:** IP 전화 서버를 업무망과 다른 구간에 두고 전화망에서 서버망으로 가는 접속을 막습니다.
- **전화 시스템 패치:** 인터넷에 열린 통신 장비도 서버와 같은 기한으로 패치합니다.
- **일일 백업:** 이번처럼 전날 구성으로 되돌릴 수 있도록 매일 백업하고 복구를 시험합니다.

## 참고 자료

- GovTech, AI Bot Infiltrates Internet Phone Lines in Erie County, N.Y. (2026.12.22): https://www.govtech.com/security/ai-bot-infiltrates-internet-phone-lines-in-erie-county-n-y

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
