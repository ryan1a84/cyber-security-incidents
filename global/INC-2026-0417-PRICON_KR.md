# [사고 기록] Pricon Microelectronics (야마이치전자 자회사, 필리핀)

> 한 줄 요약: 일본 야마이치전자의 필리핀 자회사 랜섬웨어 감염. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0417-PRICON |
| 대상 | Pricon Microelectronics (야마이치전자 자회사, 필리핀) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.17 |
| 유형 | 랜섬웨어 |
| 피해 | 필리핀 생산 자회사 랜섬웨어 감염 |
| 원인 | 랜섬웨어 감염, 침투 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일본 커넥터·소켓 업체 야마이치전자의 필리핀 자회사 Pricon Microelectronics가 랜섬웨어 공격을 받았다고 모회사가 4월 17일 확인했습니다 [보도]. 생산 영향과 유출 규모는 공개되지 않았습니다.

## 2. 공격 기법

- 4월 17일 야마이치전자가 필리핀 자회사 랜섬웨어 공격을 조사 중이라고 밝혔습니다. [보도] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))
- LockBit이 이 회사를 피해 목록에 올렸습니다. [주장] ([Comparitech, Ransomware roundup: April 2026 (2026.4 정리)](https://comparitech.com/news/ransomware-roundup-april-2026))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BlackFog·Comparitech 4월 랜섬웨어 정리(모회사 공시 인용).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 해외 생산 법인의 외부 노출 장비와 본사 연결 구간부터 점검합니다.
- **피해 줄이기:** 해외 법인 망을 본사·다른 법인과 분리하고 백업을 오프라인으로 둡니다.

## 참고 자료

- BlackFog, The State of Ransomware: April 2026 (2026.4 정리): https://blackfog.com/the-state-of-ransomware-april-2026
- Comparitech, Ransomware roundup: April 2026 (2026.4 정리): https://comparitech.com/news/ransomware-roundup-april-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
