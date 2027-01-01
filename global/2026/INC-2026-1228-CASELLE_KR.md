# [사고 기록] Caselle (지자체 요금·회계 소프트웨어, 9개 주 이용, 미국)

> 한 줄 요약: 9개 주 지자체 등 18곳 요금 납부 차질, 일부 고객 계정·청구 기록 접근. 호스팅 서비스 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1228-CASELLE |
| 대상 | Caselle (지자체 요금·회계 소프트웨어, 9개 주 이용, 미국) |
| 구분 | 해외 |
| 발생일 | 12.25 |
| 공개일 | 12.28 |
| 유형 | 서비스 중단 |
| 피해 | 9개 주 지자체 등 18곳 요금 납부 차질, 일부 고객 계정·청구 기록 접근 |
| 원인 | 호스팅 서비스 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.25: 무단 활동을 막고 온라인 서비스를 내렸습니다. [보도]
- 아이오와주 노워크·클라이브, 일리노이주 우드스톡이 수도 고객 기록 접근을 알렸습니다. [보도]
- 이름·주소·계정번호·청구 이력이 대상입니다. 카드·계좌 전체 번호가 나간 증거는 없다고 했습니다. [보도]
- 일부 도시의 중단은 시기와 업체로 미뤄 본 것입니다. [추정]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([DysruptionHub, Caselle cyber incident profile (2026.12.30)](https://dysruptionhub.com/incidents/profiles/caselle-inc-2026-01/))
- 찾아본 곳: DysruptionHub, HOL. 회사 공지는 찾지 못함.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 요금 시스템을 맡긴 지자체는 업체에 자기 고객 기록의 접근 로그를 요청합니다.
- **납부 중단:** 전산이 멈춘 동안 연체료와 단수를 미루는 기준을 미리 정합니다.

## 참고 자료

- DysruptionHub, Caselle cyber incident profile (2026.12.30): https://dysruptionhub.com/incidents/profiles/caselle-inc-2026-01/
- DysruptionHub, Caselle cyberattack disrupts utility payments (2026.12.30): https://dysruptionhub.com/caselle-cyberattack-utility-payments/
- HOL, Caselle breach exposes utility account data (2026.12.31): https://hol.org/blog/caselle-utility-billing-breach

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
