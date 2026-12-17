# [사고 기록] Ricardo (SMG 온라인 마켓, 스위스)

> 한 줄 요약: 스위스 중고거래 플랫폼 Ricardo 약 89만 계정 정보 노출. 취약점으로 접근, 종류 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1009-RICARDO-SMG |
| 대상 | Ricardo (SMG 온라인 마켓, 스위스) |
| 구분 | 해외 |
| 발생일 | 10.7 |
| 공개일 | 10.9 |
| 유형 | 정보 유출 |
| 피해 | 약 89만 계정 이름·주소·전화번호 노출 |
| 원인 | 취약점 악용 무단 접근, 취약점 종류 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- SMG 스위스 마켓플레이스 그룹이 운영하는 Ricardo가 10월 7일 서버의 수상한 활동을 탐지했다고 밝혔습니다 [공식].
- 약 89만 개 계정의 이름·우편 주소·전화번호(법인 회원은 회사명)가 노출됐고, 메일 주소와 비밀번호는 영향이 없었습니다 [공식].
- 연방 데이터보호청(FDPIC)에 신고하고 경찰 고소와 국가사이버보안센터(NCSC) 보고를 예고했습니다 [공식].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 무단 접근을 가능하게 한 취약점을 완전히 고쳤다고 했지만, 취약점 종류와 악용 방식은 공개하지 않았습니다. [공식] ([SMG Swiss Marketplace Group(EQS News), Ricardo fixes security vulnerability affecting user data (2026.10.9)](https://live.deutsche-boerse.com/news/Ricardo-fixes-security-vulnerability-affecting-user-data-e3fdb090-bd04-439a-86b1-d06c30700c5a))
- 찾아본 곳: SMG 보도자료(EQS News 배포).

## 3. 재발 방지 점검 포인트

- **취약점:** 회원 정보를 돌려주는 웹·API 기능의 인가 검사와 패치 상태를 점검합니다. (추정 경로 기준)
- **대량 조회:** 한 출처에서 회원 프로필을 연속 조회하면 막는 조회량 제한을 둡니다.

## 참고 자료

- SMG Swiss Marketplace Group(EQS News), Ricardo fixes security vulnerability affecting user data (2026.10.9): https://live.deutsche-boerse.com/news/Ricardo-fixes-security-vulnerability-affecting-user-data-e3fdb090-bd04-439a-86b1-d06c30700c5a

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
