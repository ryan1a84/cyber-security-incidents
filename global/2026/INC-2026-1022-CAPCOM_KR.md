# [사고 기록] 캡콤 (일본)

> 한 줄 요약: 1,177만 건, 196개 계정 비밀번호 변경. 불법 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1022-CAPCOM |
| 대상 | 캡콤 (일본) |
| 구분 | 해외 게임사 |
| 발생일 | 10.19 |
| 공개일 | 10.22 |
| 유형 | - |
| 피해 | 1,177만 건, 196개 계정 비밀번호 변경 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | - |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 대량 회원 DB: 캡콤 1,177만 건, 한게는 복구를 포기하고 서비스를 조기 종료할 만큼 피해가 컸습니다 [공식]. 두 곳 모두 침투 경로는 공개하지 않았습니다.

## 2. 공격 기법

- 10월 19일 이상 접근 흔적을 찾아 즉시 차단하고 같은 날 침해를 확인했습니다. [공식] ([SmartScope, CAPCOM ID 불법 접근 정리(캡콤 10.22 공지 기준) (2026.10)](https://smartscope.blog/blog/capcom-id-unauthorized-access-data-breach-checking-if-2026/))
- 10월 20일 조사에서 196개 계정 비밀번호가 무단으로 변경된 사실을 확인했습니다. [공식] ([SmartScope, CAPCOM ID 불법 접근 정리(캡콤 10.22 공지 기준) (2026.10)](https://smartscope.blog/blog/capcom-id-unauthorized-access-data-breach-checking-if-2026/))
- 유출 항목엔 계정 생성일, 최종 로그인 일시·IP, 로그인 횟수가 포함됐습니다. [공식] ([SmartScope, CAPCOM ID 불법 접근 정리(캡콤 10.22 공지 기준) (2026.10)](https://smartscope.blog/blog/capcom-id-unauthorized-access-data-breach-checking-if-2026/))
- 공격 수법은 파악해 대응했다고 했지만 내용은 밝히지 않았습니다. [보도] ([SmartScope, CAPCOM ID 불법 접근 정리(캡콤 10.22 공지 기준) (2026.10)](https://smartscope.blog/blog/capcom-id-unauthorized-access-data-breach-checking-if-2026/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 회원 DB에 닿는 외부 경로와 관리자 계정 권한부터 점검합니다.
- **비밀번호 변경:** 여러 계정에 몰린 무단 비밀번호 변경을 묶어 탐지합니다.

## 참고 자료

- ScanNetSecurity, 캡콤 CAPCOM ID 불법 접근 (2026.10.27): https://scan.netsecurity.ne.jp/article/2026/10/27/56585.html
- SmartScope, CAPCOM ID 불법 접근 정리(캡콤 10.22 공지 기준) (2026.10): https://smartscope.blog/blog/capcom-id-unauthorized-access-data-breach-checking-if-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
