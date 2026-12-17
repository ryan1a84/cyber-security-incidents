# [사고 기록] 삼성전자 (북미 광고 벤더)

> 한 줄 요약: 미국 TV 시청 기록 등(주장). 광고 데이터 처리 벤더 사고.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1114-SAMSUNG-US-ADVENDOR |
| 대상 | 삼성전자 (북미 광고 벤더) |
| 구분 | 국내 |
| 발생일 | 미공개 |
| 공개일 | 11.14 |
| 유형 | 공급망(위탁사) |
| 피해 | 미국 TV 시청 기록 등(주장) |
| 원인 | 광고 데이터 처리 벤더 사고 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공격자 주장. 벤더 사고는 회사 인정] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 랜섬웨어 조직 N0n이 11월 14일 유출 사이트에 삼성전자를 올렸습니다 [공격자 주장].
- 회사 설명: 북미 광고 데이터 처리를 돕던 제3자 벤더의 사고를 인지했고, 벤더와 함께 조사 중 [공식].
- 주장 데이터: 미국 스마트TV 시청 기록(ACR), 가구 단위 지역, 광고 모델 학습 자료. 진위와 개인정보 포함 여부는 미확인.

## 2. 공격 기법

- 삼성은 벤더 1차 조사에서 일부 삼성 정보가 영향받았을 수 있다고 했습니다. [공식] ([Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19)](https://cybernews.com/security/samsung-smart-tv-data-breach/))
- 해당 벤더는 북미 서비스사업(삼성 애즈)의 광고 데이터 처리를 맡았습니다. [공식] ([Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19)](https://cybernews.com/security/samsung-smart-tv-data-breach/))
- n0n은 협상 타이머가 끝나자 약 220MB를 유출 사이트에 공개했습니다. [주장] ([Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19)](https://cybernews.com/security/samsung-smart-tv-data-breach/))
- 공개 자료에 삼성 데이터웨어하우스 접근 설문서가 포함됐다고 합니다. [주장] ([Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19)](https://cybernews.com/security/samsung-smart-tv-data-breach/))
- n0n은 같은 주 Visa·Mastercard·JPMorgan 등도 피해자로 올렸습니다. [보도] ([Daily Security Review, Extortion Group n0n Leaks 220MB It Claims Is Samsung Data (2026.11.20)](https://dailysecurityreview.com/cyber-security/extortion-group-n0n-leaks-220mb-it-claims-is-samsung-data/))
- 벤더명과 침투 방법은 공개되지 않았습니다. [보도] ([Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19)](https://cybernews.com/security/samsung-smart-tv-data-breach/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 광고 벤더에 넘긴 시청 기록(ACR) 범위와 벤더 접근 권한부터 점검합니다.

## 참고 자료

- SamMobile, Thousands of internal Samsung documents leaked (2026.12.11): https://www.sammobile.com/news/thousands-of-internal-samsung-documents-leaked-in-latest-cyberattack/
- Android Headlines, Samsung cloud partner breach (2026.12.11): https://www.androidheadlines.com/2026/12/samsung-cloud-partner-breach-internal-documents.html
- Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19): https://cybernews.com/security/samsung-smart-tv-data-breach/
- Daily Security Review, Extortion Group n0n Leaks 220MB It Claims Is Samsung Data (2026.11.20): https://dailysecurityreview.com/cyber-security/extortion-group-n0n-leaks-220mb-it-claims-is-samsung-data/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
