# [사고 기록] 베일러 스콧 앤드 화이트 헬스 (병원 그룹, 텍사스주, 미국)

> 한 줄 요약: 약 878만 명 이름·생년월일·연락처, 일부 사회보장번호. 일부 전산 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1229-BAYLOR-SCOTT-WHITE |
| 대상 | 베일러 스콧 앤드 화이트 헬스 (병원 그룹, 텍사스주, 미국) |
| 구분 | 해외 |
| 발생일 | 11.7~11.11 |
| 공개일 | 12.29 |
| 유형 | 정보 유출 |
| 피해 | 약 878만 명 이름·생년월일·연락처, 일부 사회보장번호 |
| 원인 | 일부 전산 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 11.7~11.11: 외부인이 개인정보를 가져갔습니다. 11.11께 침입을 찾았습니다. [보도]
- 12.29: 통지서를 보내기 시작했습니다. 12.30 텍사스주에 8,775,696명으로 신고된 사실이 알려졌습니다. [보도]
- 텍사스 주민이 약 797만 명입니다. 전자의무기록은 영향이 없다고 했습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Bitdefender, Data breach at Baylor Scott & White (2026.12.31)](https://www.bitdefender.com/en-us/blog/hotforsecurity/baylor-scott-white-data-breach))
- 찾아본 곳: Bitdefender, FOX 4. WFAA 기사는 열리지 않음.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 진료기록 밖의 행정·청구 DB에 사회보장번호가 얼마나 있는지 찾습니다.
- **탐지:** 나흘 동안의 반출을 잡도록 서버별 외부 전송량에 경보를 겁니다.

## 참고 자료

- Bitdefender, Data breach at Baylor Scott & White (2026.12.31): https://www.bitdefender.com/en-us/blog/hotforsecurity/baylor-scott-white-data-breach
- FOX 4, Baylor Scott & White data breach (2026.12.31): https://www.fox4news.com/news/baylor-scott-white-data-breach-exposes-personal-info-nearly-8-million-texans

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
