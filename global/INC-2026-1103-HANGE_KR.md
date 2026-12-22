# [사고 기록] 한게 (쵸콧토랜드 등, 일본)

> 한 줄 요약: 해시 비밀번호 6.2만 건 등, 서비스 종료. 서버 불법 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1103-HANGE |
| 대상 | 한게 (쵸콧토랜드 등, 일본) |
| 구분 | 해외 게임사 |
| 발생일 | 11.3 |
| 공개일 | 11.3 |
| 유형 | - |
| 피해 | 해시 비밀번호 6.2만 건 등, 서비스 종료 |
| 원인 | 서버 불법 접근, 경로 미공개 |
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

- 11월 3일 외부 불법 접근 가능성을 탐지해 23시 긴급 점검, 통신 경로를 차단했습니다. [공식] ([SmartScope, 한게 불법 접근 정리(ENSAPIA Tokyo 제4보 기준) (2026.11)](https://smartscope.blog/blog/hange-personal-information-leaked-via-unauthorized-access-ensapia-2026/))
- 11월 4일엔 ID·비밀번호 유출 흔적이 없다 했으나 11월 13일 해시 비밀번호 유출을 확인했습니다. [공식] ([SmartScope, 한게 불법 접근 정리(ENSAPIA Tokyo 제4보 기준) (2026.11)](https://smartscope.blog/blog/hange-personal-information-leaked-via-unauthorized-access-ensapia-2026/))
- 침투 경로와 비밀번호 해시 방식은 공개되지 않았고 외부 보안업체가 조사 중입니다. [보도] ([issoh 테크블로그, 한게 불법 접근 정리 (2026.11.30)](https://www.issoh.co.jp/tech/details/19731/))
- 10월 22일 PHP 취약점 대응으로 아바타 이미지 서버를 멈췄으나, 침해와 연관성은 미공개입니다. [보도] ([issoh 테크블로그, 한게 불법 접근 정리 (2026.11.30)](https://www.issoh.co.jp/tech/details/19731/))
- 노후 시스템으로는 보안 강화가 어렵다며 재개 대신 새 플랫폼 재구축을 택했습니다. [공식] ([패미통, 한게 서비스 조기 종료 (2026.11.30)](https://www.famitsu.com/article/202611/95591))
- 마스킹된 카드번호 일부 2,961건과 보안코드 6건도 유출됐습니다. [공식] ([issoh 테크블로그, 한게 불법 접근 정리 (2026.11.30)](https://www.issoh.co.jp/tech/details/19731/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 노후 웹 서버의 PHP 버전과 외부 노출 서버부터 점검합니다.
- **카드 정보:** 카드 보안코드는 어떤 경우에도 저장하지 않습니다.

## 참고 자료

- 패미통, 한게 서비스 조기 종료 (2026.11.30): https://www.famitsu.com/article/202611/95591
- SmartScope, 한게 불법 접근 정리(ENSAPIA Tokyo 제4보 기준) (2026.11): https://smartscope.blog/blog/hange-personal-information-leaked-via-unauthorized-access-ensapia-2026/
- issoh 테크블로그, 한게 불법 접근 정리 (2026.11.30): https://www.issoh.co.jp/tech/details/19731/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
