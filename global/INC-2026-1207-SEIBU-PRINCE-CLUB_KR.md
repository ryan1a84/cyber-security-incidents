# [사고 기록] 세이부 HD·세이부 프린스호텔 (SEIBU PRINCE CLUB, 일본)

> 한 줄 요약: 회원 약 286만 명, PASMO 번호 등. 앱 전용 회원 조회 기능에 외부에서 직접 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1207-SEIBU-PRINCE-CLUB |
| 대상 | 세이부 HD·세이부 프린스호텔 (SEIBU PRINCE CLUB, 일본) |
| 구분 | 해외 |
| 발생일 | 11.19~12.1 |
| 공개일 | 12.7 |
| 유형 | 정보 유출 |
| 피해 | 회원 약 286만 명, PASMO 번호 등 |
| 원인 | 앱 전용 회원 조회 기능에 외부에서 직접 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-25 |

## 1. 사건 개요

- 세이부 홀딩스와 세이부 프린스호텔이 12월 7일 SEIBU PRINCE CLUB 회원 약 286만 명 정보 유출을 발표했습니다 [공식].
- 앱이 회원 정보를 보여 줄 때 쓰는 조회 기능을 공격자가 앱 밖에서 직접 불렀습니다 [공식]. 노출 API 사례로 배울 점이 큽니다.
- 위탁 숙박 예약 시스템 침해(약 1,800건)는 별건 기록 INC-2026-1217-SEIBU-PRINCE-BOOKING에 있습니다 [공식].

## 2. 공격 기법

- 11월 19일~12월 1일 제3자가 'Seibu Prince Global Rewards' 앱의 회원 정보 조회 기능에 앱을 거치지 않고 외부에서 직접 반복 접근했습니다. [공식] ([ScanNetSecurity, 西武「SEIBU PRINCE CLUB」会員約286万人の個人情報が漏えい (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html))
- API 인증 결함인지 등 구체적 방식은 밝히지 않았습니다. [공식] ([ScanNetSecurity, 西武「SEIBU PRINCE CLUB」会員約286万人の個人情報が漏えい (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html))
- 앱 전용 조회 기능이 앱 밖 호출을 걸러내지 못한 구조로 보입니다. [추정] ([ScanNetSecurity, 西武「SEIBU PRINCE CLUB」会員約286万人の個人情報が漏えい (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html))
- 12월 4일 웹 마이페이지 '관심·선호' 항목의 수상한 접근을 알아채 등록·변경·삭제를 멈췄고, 이어 앱의 회원 조회 호출 기능을 중단했습니다. [공식] ([ScanNetSecurity, 西武「SEIBU PRINCE CLUB」会員約286万人の個人情報が漏えい (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html))
- 고객번호(가족 포함)·이름·생년월일·성별·결혼 여부·주소·전화·이메일·포인트 잔액·PASMO 번호(일본 거주자) 등이 나갔고 비밀번호·카드번호는 빠졌습니다. [공식] ([ScanNetSecurity, 西武「SEIBU PRINCE CLUB」会員約286万人の個人情報が漏えい (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html))
- PASMO는 이 사고로 카드에서 안드로이드로 옮기는 기능을 멈췄습니다. [보도] ([ScanNetSecurity, 2026年12月の情報漏えい事故 原因別 記事一覧:不正アクセス (2026.12)](https://scan.netsecurity.ne.jp/special/3359/202612/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))

## 3. 재발 방지 점검 포인트

- **앱 전용 API:** 앱에서만 부르는 회원 조회 API도 서버에서 세션·토큰과 회원 소유권을 검증합니다. (추정 경로 기준)
- **반복 조회 탐지:** 회원번호를 바꿔 가며 반복 호출하는 패턴을 레이트 리밋과 탐지 룰로 잡습니다. (추정 경로 기준)
- **연계 식별자:** PASMO 번호 같은 외부 연계 식별자는 조회 응답에서 마스킹합니다.

## 참고 자료

- ScanNetSecurity, 西武「SEIBU PRINCE CLUB」会員約286万人の個人情報が漏えい (2026.12.14): https://scan.netsecurity.ne.jp/article/2026/12/14/57034.html
- ScanNetSecurity, 2026年12月の情報漏えい事故 原因別 記事一覧:不正アクセス (2026.12.15): https://scan.netsecurity.ne.jp/special/3359/202612/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
