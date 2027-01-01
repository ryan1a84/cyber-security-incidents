# [사고 기록] France Titres (운전면허 신청 시스템, 프랑스)

> 한 줄 요약: 전국 운전면허 온라인 신청 중단, 유출 없음(내무부 발표). 기관 정보시스템 침입, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1231-FRANCE-TITRES-LICENCE |
| 대상 | France Titres (운전면허 신청 시스템, 프랑스) |
| 구분 | 해외 |
| 발생일 | 12.30 중단 |
| 공개일 | 12.31 |
| 유형 | 서비스 중단 |
| 피해 | 전국 운전면허 온라인 신청 중단, 유출 없음(내무부 발표) |
| 원인 | 기관 정보시스템 침입, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.30 저녁: 면허 신청 서비스를 예방 차원에서 멈췄습니다. [보도]
- 12.31: 내무장관이 시스템 침입을 확인했습니다. 자료 반출은 없다고 했습니다. [보도]
- 4월 1,170만 계정 유출(INC-2026-0420-FRANCE-TITRES)과의 관련은 확인되지 않았습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Cyberattaque.org, ANTS 새 사이버 공격 확인 (프랑스어) (2026.12.31)](https://www.cyberattaque.org/ants-une-nouvelle-cyberattaque-confirmee-les-demandes-de-permis-de-conduire-suspendues/))
- 찾아본 곳: Cyberattaque.org. 프랑스앵포 기사는 열리지 않음.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 4월 사고 뒤 남은 계정·토큰·연동 키를 다시 점검합니다.
- **분리:** 신분증·면허·차량 서비스를 나눠 한 곳만 끊을 수 있게 합니다.

## 참고 자료

- Cyberattaque.org, ANTS 새 사이버 공격 확인 (프랑스어) (2026.12.31): https://www.cyberattaque.org/ants-une-nouvelle-cyberattaque-confirmee-les-demandes-de-permis-de-conduire-suspendues/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
