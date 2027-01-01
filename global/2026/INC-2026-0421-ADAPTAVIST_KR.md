# [사고 기록] Adaptavist Group (아틀라시안 파트너, 영국)

> 한 줄 요약: 침해 사고 조사 중. 고객 기록·소스코드 탈취는 공격자 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0421-ADAPTAVIST |
| 대상 | Adaptavist Group (아틀라시안 파트너, 영국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.21 |
| 유형 | 정보 유출 |
| 피해 | 고객 기록 수십만 건·소스코드 탈취 주장 |
| 원인 | The Gentlemen 그룹 침해 주장, 회사 조사 중 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 아틀라시안 앱·컨설팅 업체 Adaptavist Group이 보안 사고를 조사 중이라고 밝혔습니다 [보도]. The Gentlemen 그룹은 고객 기록 수십만 건과 소스코드를 빼냈다고 주장했습니다 [주장].

## 2. 공격 기법

- 4월 21일 Adaptavist가 사고를 조사 중이라고 확인했다는 보도가 나왔습니다. [보도] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))
- 공격 그룹은 고객 기록 수십만 건과 소스코드를 가져갔다고 주장했습니다. [주장] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BlackFog 4월 랜섬웨어 정리(The Register 인용).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 소스 저장소·고객 DB에 닿는 계정과 외부 노출 서비스부터 점검합니다.
- **피해 줄이기:** 저장소 대량 복제와 고객 데이터 내보내기를 탐지합니다.

## 참고 자료

- BlackFog, The State of Ransomware: April 2026 (2026.4 정리): https://blackfog.com/the-state-of-ransomware-april-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
