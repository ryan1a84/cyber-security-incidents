# [사고 기록] 프랑스 재정경제부 공공재정총국 DGFiP (프랑스)

> 한 줄 요약: 개인·사업자 67만 8천 명 과세 정보 유출. '접근 지점' 통한 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0814-FRANCE-DGFIP |
| 대상 | 프랑스 재정경제부 공공재정총국 DGFiP (프랑스) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 8.14 |
| 유형 | 정보 유출 |
| 피해 | 개인·사업자 67만 8천 명 과세 정보 유출 |
| 원인 | '접근 지점' 통한 침해, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 프랑스 재정경제부가 세무 데이터 유출을 공개했습니다 [공식]. 공격자 'ZeroBytes'가 8월 12일 해킹 포럼에 판매 글을 올렸고, 정부 발표는 67만 8천 명입니다 [보도].

## 2. 공격 기법

- 재정경제부는 개인·사업자 678,000명이 영향을 받았고, 이용된 '접근 지점'을 닫았다고 밝혔습니다. [공식] ([BleepingComputer, French tax authority data breach affects 678,000 individuals (2026.08)](https://www.bleepingcomputer.com/news/security/french-tax-authority-data-breach-affects-678-000-individuals/))
- 유출 항목은 기준 과세소득·가족계수·원천징수율, 사업자명·SIREN 번호, 부동산 지적 정보이며 온라인 계정 비밀번호는 빠졌다고 했습니다. [공식] ([BleepingComputer, French tax authority data breach affects 678,000 individuals (2026.08)](https://www.bleepingcomputer.com/news/security/french-tax-authority-data-breach-affects-678-000-individuals/))
- ZeroBytes는 약 2천만 명 데이터 접근, 200만 명 이상 기록 탈취를 주장했지만 검증되지 않았습니다. [주장] ([BleepingComputer, French tax authority data breach affects 678,000 individuals (2026.08)](https://www.bleepingcomputer.com/news/security/french-tax-authority-data-breach-affects-678-000-individuals/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BleepingComputer(재정경제부 발표 인용).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 세무 데이터에 닿는 외부 '접근 지점'(위탁·연계 계정, API)을 전수 조사합니다.
- **탐지:** 과세 정보 대량 조회를 계정별로 묶어 탐지하고, 해킹 포럼 판매 글 감시를 상시화합니다.

## 참고 자료

- BleepingComputer, French tax authority data breach affects 678,000 individuals (2026.08.17): https://www.bleepingcomputer.com/news/security/french-tax-authority-data-breach-affects-678-000-individuals/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
