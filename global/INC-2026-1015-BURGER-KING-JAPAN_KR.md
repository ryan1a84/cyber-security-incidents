# [사고 기록] BK재팬 (버거킹 재팬, 일본)

> 한 줄 요약: 버거킹 재팬 앱 회원 1,118만 건 유출, 데이터가 온라인에 풀림. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1015-BURGER-KING-JAPAN |
| 대상 | BK재팬 (버거킹 재팬, 일본) |
| 구분 | 해외 |
| 발생일 | 10.2 |
| 공개일 | 10.15 |
| 유형 | 정보 유출 |
| 피해 | 앱 회원 1,118만 건 유출, 데이터 온라인 공개 |
| 원인 | 앱 회원정보 관리 서버 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 버거킹 재팬이 10월 15일 보도자료로 앱 회원정보 서버 침해를 공개했습니다 [공식].
- 10월 2~7일 무단 접근으로 1,118만 건의 이름·생년월일·성별·메일·전화번호·주문 이력이 새 나갔고, 데이터는 이후 온라인에 유출됐습니다 [보도].
- 카드번호는 해당 서버에 저장하지 않았고, 로그인 정보 접근 흔적은 없다고 했습니다 [공식].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 공식 앱 회원정보 관리 서버에 접근했다는 것 외에 침투 방법은 공개하지 않았고, 외부 전문가와 조사 중입니다. [보도] ([BleepingComputer, Burger King Japan data breach exposes 11 million customer records (2026.10.16)](https://bleepingcomputer.com/news/security/burger-king-japan-data-breach-exposes-11-million-customer-records))
- 찾아본 곳: 회사 보도자료를 인용한 BleepingComputer 보도.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 앱 회원정보 서버로 들어오는 API·관리 접속 경로를 점검하고 외부 노출을 줄입니다.
- **더 일찍 잡기:** 6일간 이어진 접근을 줄이도록 회원 DB 대량 조회·반출 경보를 둡니다.

## 참고 자료

- BleepingComputer, Burger King Japan data breach exposes 11 million customer records (2026.10.16): https://bleepingcomputer.com/news/security/burger-king-japan-data-breach-exposes-11-million-customer-records

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
