# [사고 기록] 올랭피크 드 마르세유 (프랑스)

> 한 줄 요약: 공격 시도 확인, 40만 명 DB 판매는 주장. 사이버 공격, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0224-OLYMPIQUE-MARSEILLE |
| 대상 | 올랭피크 드 마르세유 (프랑스) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.24 |
| 유형 | 정보 유출 |
| 피해 | 공격 시도 확인, 40만 명 DB 판매는 주장 |
| 원인 | 사이버 공격, 침투 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 프랑스 프로축구 구단 올랭피크 드 마르세유가 '사이버 공격 시도'를 받았지만 빠르게 통제했다고 확인했습니다 [공식]. 공격자는 굿즈 쇼핑몰·회원 약 40만 명 DB와 Drupal 계정 2,050여 개를 판매한다고 주장했고, 구단은 CNIL에 신고했습니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 공격자는 2월 23일(월) 해킹 포럼에 샘플을 올리고 이름·주소·주문 내역·이메일·휴대전화가 든 약 40만 명 DB와 Drupal CMS 계정 2,050여 개를 가졌다고 주장했습니다. [주장] ([BleepingComputer, Olympique Marseille confirms 'attempted' cyberattack after data leak (2026.2)](https://www.bleepingcomputer.com/news/security/olympique-marseille-football-club-confirms-cyberattack-after-data-leak/))
- 구단은 다음 날 '사이버 공격 시도의 표적이 됐고 상황은 빠르게 통제됐다'며 은행 정보·비밀번호는 유출되지 않았다고 밝혔습니다. [공식] ([BleepingComputer, Olympique Marseille confirms 'attempted' cyberattack after data leak (2026.2)](https://www.bleepingcomputer.com/news/security/olympique-marseille-football-club-confirms-cyberattack-after-data-leak/))
- 범위를 조사 중이며 CNIL 신고와 고소를 했고, 팬들에게 피싱 주의를 당부했습니다. [공식] ([BleepingComputer, Olympique Marseille confirms 'attempted' cyberattack after data leak (2026.2)](https://www.bleepingcomputer.com/news/security/olympique-marseille-football-club-confirms-cyberattack-after-data-leak/))
- 찾아본 곳: BleepingComputer(구단 성명 인용).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** Drupal CMS와 쇼핑몰 관리자 계정·플러그인 패치 상태부터 점검합니다.
- **팬 데이터:** 쇼핑몰·멤버십 DB를 CMS 서버와 나누고 관리자 화면은 외부 접근을 막습니다.

## 참고 자료

- BleepingComputer, Olympique Marseille confirms 'attempted' cyberattack after data leak (2026.2): https://www.bleepingcomputer.com/news/security/olympique-marseille-football-club-confirms-cyberattack-after-data-leak/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
