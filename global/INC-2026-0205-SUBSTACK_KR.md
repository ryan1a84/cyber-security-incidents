# [사고 기록] Substack (미국)

> 한 줄 요약: 이용자 이메일·전화번호 유출, 규모 미공개. 시스템 결함으로 무단 접근, 상세 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0205-SUBSTACK |
| 대상 | Substack (미국) |
| 구분 | 해외 |
| 발생일 | 2025.10 |
| 공개일 | 2.5 |
| 유형 | 정보 유출 |
| 피해 | 이용자 이메일·전화번호 유출, 규모 미공개 |
| 원인 | 시스템 결함으로 무단 접근, 상세 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 뉴스레터 플랫폼 Substack이 시스템 문제로 제3자가 이용자 이메일·전화번호와 일부 메타데이터에 접근했다고 알렸습니다 [공식]. 2월 3일 발견했지만 데이터는 2025년 10월 것이었고, 해커는 약 70만 명분이라고 주장했습니다 [주장].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- CEO 크리스 베스트는 '시스템 문제'로 제3자가 제한된 이용자 데이터에 무단 접근했고, 문제는 고쳤다고 밝혔습니다. [공식] ([The Record, Substack data breach notification (2026.2)](https://therecord.media/substack-data-breach-notification))
- 2월 3일 발견했으며 유출 데이터는 2025년 10월 시점이라고 했습니다. 카드번호·비밀번호·금융 정보는 유출되지 않았다고 했습니다. [공식] ([The Record, Substack data breach notification (2026.2)](https://therecord.media/substack-data-breach-notification))
- 해커는 약 70만 명의 이름·사용자 ID·Stripe ID·프로필 정보까지 가졌다고 주장했지만 확인되지 않았습니다. [주장] ([The Record, Substack data breach notification (2026.2)](https://therecord.media/substack-data-breach-notification))
- 찾아본 곳: The Record(Substack 공지 인용), CM-Alliance 2월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 이용자 연락처를 돌려주는 API·관리 기능에 권한 검증이 빠진 곳이 없는지 점검합니다.
- **탐지 지연:** 2025년 10월 데이터가 이듬해 2월에 발견됐습니다. 연락처 테이블 대량 조회를 로그로 남기고 경보를 겁니다.

## 참고 자료

- The Record, Substack data breach notification (2026.2): https://therecord.media/substack-data-breach-notification
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
