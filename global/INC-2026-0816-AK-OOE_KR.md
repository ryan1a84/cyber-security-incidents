# [사고 기록] 오버외스터라이히주 노동회의소 AK OÖ (오스트리아)

> 한 줄 요약: 노동자 의무가입 기관 AK OÖ 시스템 침해. 흔적 삭제로 유출 범위 확인 못 해 전 회원에 통지.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0816-AK-OOE |
| 대상 | 오버외스터라이히주 노동회의소 AK OÖ (오스트리아) |
| 구분 | 해외 |
| 발생일 | 8.10 |
| 공개일 | 8.16 |
| 유형 | 정보 유출 |
| 피해 | 회원 데이터 접근 가능성, 범위 확인 불가 |
| 원인 | IT 시스템 일부 불법 접근, 공격자가 흔적 삭제 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- AK 오버외스터라이히는 8월 10일 사이버 범죄자의 공격을 받았다고 8월 16일 공지했습니다 [공식].
- 공격자가 흔적을 지워 유출 범위를 확인할 수 없어, 회원 데이터가 영향을 받았다고 보고 GDPR 34조에 따라 우편 통지했습니다 [공식].
- Comparitech는 이 건을 The Gentlemen 랜섬웨어 피해로, 최대 27만 명 영향 가능으로 집계했습니다 [보도].

## 2. 공격 기법

- 신원 미상 공격자가 IT 시스템 일부에 접근했고 데이터에도 닿았습니다. [공식] ([AK Oberösterreich, 사이버 공격 회원 안내 (2026.8)](https://ooe.arbeiterkammer.at/service/presse/Cyberangriff-auf-die-AK-Oberoesterreich.html))
- AK는 경찰 고발과 개인정보 감독기관 신고를 하고 IT 인프라 전체를 격리 환경으로 옮겼습니다. [공식] ([AK Oberösterreich, 사이버 공격 회원 안내 (2026.8)](https://ooe.arbeiterkammer.at/service/presse/Cyberangriff-auf-die-AK-Oberoesterreich.html))
- Comparitech는 The Gentlemen 소행으로 분류했습니다. [보도] ([Comparitech, 2026년 8월 랜섬웨어 정리 (2026.8)](https://www.comparitech.com/news/ransomware-roundup-august-2026/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: AK OÖ 공지, Comparitech 8월 랜섬웨어 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 회원 DB를 가진 공공 성격 기관은 외부 접속 장비와 관리자 계정, 로그 보존 위치(공격자가 못 지우는 곳)를 점검합니다.
- **피해 줄이기:** 로그를 별도 저장소로 실시간 전송해 흔적 삭제에도 유출 범위를 확정할 수 있게 합니다.

## 참고 자료

- AK Oberösterreich, Cyberangriff auf die AK Oberösterreich: Aktuelle Informationen für unsere Mitglieder (2026.8.16): https://ooe.arbeiterkammer.at/service/presse/Cyberangriff-auf-die-AK-Oberoesterreich.html
- Comparitech, Ransomware roundup: August 2026 (2026.8 집계): https://www.comparitech.com/news/ransomware-roundup-august-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
