# [사고 기록] 버지니아주 정부 (4개 기관, 미국)

> 한 줄 요약: 4개 기관 시스템 8대와 위탁사 1곳 침해, 유출 없음. 외부 노출 웹사이트를 노린 무작위 접근 시도, 상세 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1215-VIRGINIA-STATE-AGENCIES |
| 대상 | 버지니아주 정부 (4개 기관, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.15 |
| 유형 | 무단 접근 |
| 피해 | 4개 기관 시스템 8대와 위탁사 1곳 침해, 유출 없음 |
| 원인 | 외부 노출 웹사이트를 노린 무작위 접근 시도, 상세 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 버지니아주 정부는 12월 15일 기자회견에서 전주 48시간 동안 두 차례 공격을 받았고 4개 기관의 시스템 8대와 위탁사 1곳이 표적이 됐다고 밝혔습니다. 기관과 위탁사 이름은 공개하지 않았습니다. [보도]
- 영향받은 시스템은 바로 격리해 처리했고 개인정보 유출은 없다고 했습니다. 별도로 실업수당 시스템을 노린 공격은 막았습니다. [보도]
- 주 정부는 50만 달러를 들여 24시간 사이버 대응 센터를 만들고 주 방위군이 구축을 돕는다고 발표했습니다. [보도]

## 2. 공격 기법

- 주 정보책임자는 공격자가 특정 시스템을 정해 두지 않고 뚫리는 곳을 닥치는 대로 공격했다고 설명했습니다. 쓰인 취약점은 밝히지 않았습니다. [보도] ([WTVR(CBS 6), Cyberattack Update: Virginia to build cyber response center (2026.12)](https://www.wtvr.com/news/local-news/cyberattack-response-center-dec-15-2026))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([WTVR(CBS 6), Cyberattack Update: Virginia to build cyber response center (2026.12)](https://www.wtvr.com/news/local-news/cyberattack-response-center-dec-15-2026))
- 찾아본 곳: WTVR(CBS 6).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부에 열린 웹사이트 목록을 만들고 쓰지 않는 것은 닫아 무작위 공격의 표적을 줄입니다.
- **빠른 격리와 재구축:** 침해된 서버를 고치는 대신 몇 시간 안에 새 이미지로 다시 만드는 절차를 준비합니다.

## 참고 자료

- WTVR(CBS 6), Cyberattack Update: Virginia to build cyber response center (2026.12.15): https://www.wtvr.com/news/local-news/cyberattack-response-center-dec-15-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
