# [사고 기록] Double Counter (디스코드 인증 봇, 프랑스)

> 한 줄 요약: 디스코드 부계정 차단 봇 Double Counter 침해, 약 2,800만 계정 정보 유출. 방치 서버와 노출된 분석 도구가 발판.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1008-DOUBLE-COUNTER |
| 대상 | Double Counter (디스코드 인증 봇, 프랑스) |
| 구분 | 해외 |
| 발생일 | 10.4 |
| 공개일 | 10.8 |
| 유형 | 정보 유출 |
| 피해 | 디스코드 계정 약 2,800만 건 ID·IP, 이메일 100만 건 |
| 원인 | 방치된 구 서버·노출된 분석 도구 취약점→관리자 자격증명 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 디스코드 커뮤니티용 인증·부계정 차단 서비스 Double Counter가 10월 4일 약 6시간 동안 침입을 당했다고 확인했습니다 [공식].
- 디스코드 사용자 ID·이름 약 2,800만 건, IP·대략적 위치 약 2,700만 건, 이메일 약 100만 건이 새 나갔습니다 [보도].
- 탈취한 봇 토큰으로 대형 커뮤니티 약 50곳에 스팸 초대장을 뿌렸고, 회사 카드로 7,316달러가 부정 결제됐습니다 [공식].

## 2. 공격 기법

- 공격자는 이전 OVH 호스팅 환경에 남아 있던 방치 서버부터 뚫었습니다. [공식] ([Cybernews, Hackers take over Discord security bot, spam groups, and steal from credit cards (2026.10.8)](https://cybernews.com/security/discord-user-data-breach/))
- 외부에 열린 분석 도구의 취약점으로 관리자 자격증명을 얻어 클라우드 인프라에 들어갔습니다. [공식] ([Cybernews, Hackers take over Discord security bot, spam groups, and steal from credit cards (2026.10.8)](https://cybernews.com/security/discord-user-data-breach/))
- 실행 중인 봇 컨테이너에 셸을 열어 디스코드 봇 토큰을 빼내 봇 행세를 했습니다. [공식] ([Cybernews, Hackers take over Discord security bot, spam groups, and steal from credit cards (2026.10.8)](https://cybernews.com/security/discord-user-data-breach/))
- 약 5,800만 명 분량의 콜드 스토리지 DB와 행동 데이터 DB는 접근되지 않았다고 밝혔습니다. [공식] ([Cybernews, Hackers take over Discord security bot, spam groups, and steal from credit cards (2026.10.8)](https://cybernews.com/security/discord-user-data-breach/))

## 3. 재발 방지 점검 포인트

- **방치 자산:** 이전 호스팅 환경의 서버·DB를 서비스 종료와 함께 폐기하고, 자산 목록에 없는 서버를 정기적으로 찾습니다.
- **분석 도구:** 운영용 분석·모니터링 도구는 외부 공개를 막고 관리자 계정에 MFA를 겁니다.
- **봇 토큰:** 컨테이너 환경변수에 둔 토큰은 비밀 관리 도구로 옮기고, 비정상 발송 시 즉시 폐기·재발급합니다.

## 참고 자료

- Cybernews, Hackers take over Discord security bot, spam groups, and steal from credit cards (2026.10.8): https://cybernews.com/security/discord-user-data-breach/
- GRC Solutions, Global data breaches and cyber attacks in October 2026 (2026.11): https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-october-2026-at-least-67-6-million-breached-records/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
