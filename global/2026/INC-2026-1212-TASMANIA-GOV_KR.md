# [사고 기록] 태즈메이니아주 정부 (내부 전산 시스템, 호주)

> 한 줄 요약: 내부 시스템 1개 격리, 개인정보·서비스 영향 없음(주 정부 발표). 내부 시스템 사이버 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1212-TASMANIA-GOV |
| 대상 | 태즈메이니아주 정부 (내부 전산 시스템, 호주) |
| 구분 | 해외 |
| 발생일 | 12.11 |
| 공개일 | 12.12 |
| 유형 | 비인가 접근 |
| 피해 | 내부 시스템 1개 격리, 개인정보·서비스 영향 없음(주 정부 발표) |
| 원인 | 내부 시스템 사이버 공격, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 12.11 밤: 기본 전산 기능을 맡는 내부 시스템이 공격받아 격리했습니다. 부처 이름은 밝히지 않았습니다. [보도]
- 12.14~12.22: 법률구조 접수, 재무부, 해양안전청 사이트도 의심 활동으로 잠시 내렸습니다. 침해 증거는 없다고 했습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([ABC News, Tasmanian government cyber attack (2026.12.12)](https://www.abc.net.au/news/2026-12-12/tasmanian-government-cyber-attack/107493074))
- 찾아본 곳: ABC News, Pulse Tasmania.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 격리한 시스템과 같은 계정·버전을 쓰는 서버를 모두 찾습니다.
- **대체 수단:** 사이트를 내릴 때 쓸 납부·갱신 창구를 미리 정합니다.

## 참고 자료

- ABC News, Tasmanian government cyber attack (2026.12.12): https://www.abc.net.au/news/2026-12-12/tasmanian-government-cyber-attack/107493074
- Pulse Tasmania, Marine and Safety Tasmania offline (2026.12.22): https://pulsetasmania.com.au/news/marine-and-safety-tasmania-offline-in-latest-tasmanian-government-cyber-incident/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
