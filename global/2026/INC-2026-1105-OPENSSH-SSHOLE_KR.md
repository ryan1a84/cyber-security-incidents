# [사고 기록] OpenSSH SSHole (여러 나라)

> 한 줄 요약: GreyNoise 성공 체인 16건(11.9 기준), 봇넷·채굴 연계. 패치 공개 뒤 1~2일 만에 악용, 잠긴 계정 인증 우회.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1105-OPENSSH-SSHOLE |
| 대상 | OpenSSH SSHole (여러 나라) |
| 구분 | 해외 |
| 발생일 | 11.5 |
| 공개일 | 11.5 |
| 유형 | 취약점 대량 악용 |
| 피해 | GreyNoise 성공 체인 16건(11.9 기준), 봇넷·채굴 연계 |
| 원인 | 패치 공개 뒤 1~2일 만에 악용, 잠긴 계정 인증 우회 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- OpenSSH가 11월 5일 10.6p2로 SSHole(CVE-2026-123158)을 고쳤고, 약 4시간 뒤 PoC가 나왔습니다 [공식].
- 같은 날부터 공격 시도가 있었고, GreyNoise는 11월 7일 첫 실제 공격 성공을 기록했습니다. 11월 9일 기준 성공 체인 16건(6개 IP)입니다 [보도].

## 2. 공격 기법

- 비밀번호 해시가 "*"인(비밀번호 로그인을 막은) 계정에 musl 계열 리눅스(Alpine 등)에서 로그인이 됩니다. [보도] ([BleepingComputer, Hackers exploit SSHole OpenSSH flaw to breach Linux systems (2026.11.9)](https://bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems))
- 아주 긴 비밀번호를 넣으면 musl 해시 함수가 오류로 "*"를 돌려주고 OpenSSH가 이를 일치로 봅니다. [보도] ([BleepingComputer, Hackers exploit SSHole OpenSSH flaw to breach Linux systems (2026.11.9)](https://bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems))
- 공격자는 정찰·클라우드 메타데이터 조회·authorized_keys 변경을 했고, 한 사례에선 root를 얻어 원격제어 도구 TAC Agent를 심었습니다. [보도] ([BleepingComputer, Hackers exploit SSHole OpenSSH flaw to breach Linux systems (2026.11.9)](https://bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems))
- watchTower는 봇넷·채굴 활동과 연결했습니다. [보도] ([BleepingComputer, Hackers exploit SSHole OpenSSH flaw to breach Linux systems (2026.11.9)](https://bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems))

## 3. 재발 방지 점검 포인트

- **패치:** musl 계열 서버의 OpenSSH를 10.6p2 이상으로 올리거나 비밀번호 인증을 끕니다.
- **잠긴 계정:** shadow 값이 "*"인 계정의 성공 로그인과 새 SSH 키를 찾습니다.

## 참고 자료

- BleepingComputer, Hackers exploit SSHole OpenSSH flaw to breach Linux systems (2026.11.9): https://bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
