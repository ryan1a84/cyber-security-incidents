# [사고 기록] 바자즈 오토 (인도)

> 한 줄 요약: 본사·자회사 시스템 랜섬웨어 감염, 영향 범위 미공개. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0623-BAJAJ-AUTO |
| 대상 | 바자즈 오토 (인도) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 6.23 |
| 유형 | 랜섬웨어 |
| 피해 | 본사·자회사 시스템 감염, 영향 범위 미공개 |
| 원인 | 랜섬웨어, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 인도 2위 이륜차 제조사 바자즈 오토가 랜섬웨어 감염을 거래소 공시로 알렸습니다 [공식].
- 본사와 100% 자회사 Bajaj Auto Technology 시스템이 함께 걸렸습니다 [공식].
- 생산·판매 영향과 데이터 유출 여부는 밝히지 않았습니다 [보도].

## 2. 공격 기법

- 6월 23일 SEBI 공시 규정(Regulation 30)에 따라 본사와 자회사 시스템이 랜섬웨어 공격을 받았다고 공시했습니다. [공식] ([Autocar Professional, Bajaj Auto reports ransomware attack, says operations safeguarded after swift response (2026.6)](https://www.autocarpro.in/news/bajaj-auto-reports-ransomware-attack-says-operations-safeguarded-after-swift-response-133210))
- 내부 팀과 외부 보안 전문가가 바로 격리에 나섰고 지금까지 효과가 있었다며 CERT-In에 신고했습니다. [공식] ([Autocar Professional, Bajaj Auto reports ransomware attack, says operations safeguarded after swift response (2026.6)](https://www.autocarpro.in/news/bajaj-auto-reports-ransomware-attack-says-operations-safeguarded-after-swift-response-133210))
- 생산·판매·공급망 영향, 데이터 유출 여부, 공격 그룹은 공개되지 않았습니다. [보도] ([Autocar Professional, Bajaj Auto reports ransomware attack, says operations safeguarded after swift response (2026.6)](https://www.autocarpro.in/news/bajaj-auto-reports-ransomware-attack-says-operations-safeguarded-after-swift-response-133210))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Autocar Professional, cm-alliance 2026년 6월 사고 정리(Economic Times 인용).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 본사와 R&D 자회사가 함께 감염됐으므로 계열사 간 신뢰 연결과 공용 관리 계정부터 점검합니다.
- **생산망 분리:** 사무망 감염이 공장 MES로 넘어가지 않게 망 분리 상태를 확인합니다.

## 참고 자료

- Autocar Professional, Bajaj Auto reports ransomware attack, says operations safeguarded after swift response (2026.6.23): https://www.autocarpro.in/news/bajaj-auto-reports-ransomware-attack-says-operations-safeguarded-after-swift-response-133210

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
