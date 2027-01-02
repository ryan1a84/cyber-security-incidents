# [사고 기록] 버몬트주 경찰 기록 시스템 Valcour (업체 CrossWind, 미국)

> 한 줄 요약: 주 전역 경찰 출동 기록·이름·생년월일·면허번호 대량 유출 추정, 시스템 폐기. 경찰 기록 시스템 업체 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1118-VERMONT-VALCOUR |
| 대상 | 버몬트주 경찰 기록 시스템 Valcour (업체 CrossWind, 미국) |
| 구분 | 해외 |
| 발생일 | 11.11~11.12 |
| 공개일 | 11.18 |
| 유형 | 공급망 |
| 피해 | 주 전역 경찰 출동 기록·이름·생년월일·면허번호 대량 유출 추정, 시스템 폐기 |
| 원인 | 경찰 기록 시스템 업체 침해, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 11.11~11.12: 공격자가 들어와 자료를 복사했습니다. 업체는 11.16에 알았습니다. [보도]
- 11.17: 주가 시스템을 내리고 보안 사고 가능성을 알렸습니다. FBI가 수사합니다. [보도]
- 12월 초: 복구를 포기했습니다. 기관 53곳가량이 임시 시스템을 씁니다. [보도]
- 12.31: 주와 업체가 대량의 자료가 복사된 것으로 본다고 밝혔습니다. 금품 요구는 없었습니다. [보도]

## 2. 공격 기법

- 침투 방법은 미공개입니다. 주 정부 자체 시스템에 들어온 증거는 없습니다. [보도] ([Cybersixt, Vermont police data breach: Valcour records believed stolen (2026.12.31)](https://cybersixt.com/originals/vermont-valcour-data-theft))
- 찾아본 곳: WCAX, Cybersixt, Boston Globe(제목).

## 3. 재발 방지 점검 포인트

- **업체 의존:** 수사·출동 시스템은 업체가 멈춰도 쓸 수 있게 읽기 전용 사본을 기관이 갖습니다.
- **통지 시한:** 업체가 이상을 알면 바로 알리도록 계약에 시간 단위로 적습니다.

## 참고 자료

- WCAX, Vermont police records stolen in cyberattack (2026.12.31): https://www.wcax.com/2026/12/31/vermont-police-records-stolen-cyberattack/
- Cybersixt, Vermont police data breach: Valcour records believed stolen (2026.12.31): https://cybersixt.com/originals/vermont-valcour-data-theft

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
