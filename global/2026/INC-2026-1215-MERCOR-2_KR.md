# [사고 기록] Mercor (AI 데이터 라벨링, 두 번째 침해, 미국)

> 한 줄 요약: 작업 플랫폼 며칠 장애, Google·Anthropic 등 고객사 작업 중단, 유출 여부 미공개. 인프라 일부 무단 활동, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1215-MERCOR-2 |
| 대상 | Mercor (AI 데이터 라벨링, 두 번째 침해, 미국) |
| 구분 | 해외 |
| 발생일 | 11월 말 |
| 공개일 | 12.15 |
| 유형 | 무단 접근 |
| 피해 | 작업 플랫폼 며칠 장애, Google·Anthropic 등 고객사 작업 중단, 유출 여부 미공개 |
| 원인 | 인프라 일부 무단 활동, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-29 |

## 1. 사건 개요

- 11월 말 공격을 받았고 11.30부터 작업자들이 플랫폼에 들어가지 못했습니다. [보도]
- 12.15 포브스가 처음 보도했습니다. 12.17 회사 대표는 인프라 일부가 영향을 받았고 24시간 안에 막았다고 확인했습니다. [보도]
- Google과 Anthropic이 작업을 멈춘 것으로 보도됐습니다. Anthropic은 모델과 고객 정보가 침해된 증거는 없다고 했습니다. [보도]
- 3월 LiteLLM 연쇄 피해(INC-2026-0331-MERCOR)와는 별건입니다. [보도]

## 2. 공격 기법

- 사고 유형과 침투 방법은 미공개입니다. 어떤 자료가 나갔는지도 답하지 않았습니다. [보도] ([TechCrunch, Mercor 보안 사고 뒤 고객사 작업 중단 인정 (2026.12.17)](https://techcrunch.com/2026/12/17/mercor-acknowledges-customers-paused-projects-after-security-incident/))
- 찾아본 곳: TechCrunch, Forbes.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 한 해 두 번째 침해이므로 첫 사고 때의 키 교체와 남은 접근 경로 점검이 끝났는지부터 확인합니다.
- **라벨링 업체:** 과제에 필요한 데이터만 주고, 끝난 과제 데이터는 삭제 확인을 받습니다.

## 참고 자료

- TechCrunch, Mercor 보안 사고 뒤 고객사 작업 중단 인정 (2026.12.17): https://techcrunch.com/2026/12/17/mercor-acknowledges-customers-paused-projects-after-security-incident/
- Forbes, Mercor 해킹과 Google·OpenAI (2026.12.15): https://www.forbes.com/sites/richardnieva/2026/12/15/mercor-hack-google-openai/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
