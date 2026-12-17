# [사고 기록] 아틀라스 메뉴 (GTA V·CS2 치트 판매 서비스, 국가 미상)

> 한 줄 요약: 치트 이용자 약 6.4만 계정 DB가 GitHub에 공개. 공격자가 보복 목적이라며 전체 시스템 장악 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0602-ATLAS-MENU-CHEAT |
| 대상 | 아틀라스 메뉴 (GTA V·CS2 치트 판매 서비스, 국가 미상) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.2 |
| 유형 | 정보 유출 |
| 피해 | 약 6.4만 계정 이메일·IP·bcrypt 비밀번호 |
| 원인 | 시스템 장악 주장, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- GTA V와 카운터스트라이크 2용 유료 치트를 팔던 Atlas Menu의 회원 DB가 공개 GitHub 저장소로 풀렸습니다 [보도].
- Have I Been Pwned가 약 6.4만 계정을 등록했습니다. 서비스 측 공식 발표는 확인되지 않았습니다 [보도].
- 게임사 침해는 아니지만, 치트 이용자 이메일·IP가 한꺼번에 나와 게임사 쪽 부정 이용자 추적·제재 근거로도 쓰일 수 있는 자료입니다 [추정].

## 2. 공격 기법

- 공격자는 "Atlas 시스템 전체를 장악했다"고 주장했고, 동기는 사기를 쳤다는 운영자에 대한 보복이라고 했습니다. [주장] ([Help Net Security, Atlas Menu cheat service data breach (2026.6)](https://www.helpnetsecurity.com/2026/06/02/atlas-menu-cheat-service-data-breach/))
- 유출 항목은 이메일, 사용자명, IP 주소, 고객 지원 티켓, bcrypt로 해시한 비밀번호입니다. [보도] ([Help Net Security, Atlas Menu cheat service data breach (2026.6)](https://www.helpnetsecurity.com/2026/06/02/atlas-menu-cheat-service-data-breach/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Help Net Security(HIBP 등록 기준), Data Breaches Digest 23주차 목록.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 회원·결제 DB를 운영하는 소규모 서비스는 관리자 계정과 DB 외부 노출부터 점검합니다.
- **게임사 관점:** 유출된 치트 이용자 식별 정보(IP·이메일)를 자사 계정과 대조할 때는 개인정보 처리 근거를 먼저 따집니다.

## 참고 자료

- Help Net Security, Atlas Menu cheat service data breach (2026.6.2): https://www.helpnetsecurity.com/2026/06/02/atlas-menu-cheat-service-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
