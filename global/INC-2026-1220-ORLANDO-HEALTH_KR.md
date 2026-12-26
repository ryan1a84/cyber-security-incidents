# [사고 기록] Orlando Health (병원 28곳, 미국)

> 한 줄 요약: 병원 28곳 전산·전화 일부 중단, 예약·수술 차질. AI 해킹 도구 Artex 공격, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1220-ORLANDO-HEALTH |
| 대상 | Orlando Health (병원 28곳, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.20 |
| 유형 | 서비스 중단 |
| 피해 | 병원 28곳 전산·전화 일부 중단, 예약·수술 차질 |
| 원인 | AI 해킹 도구 Artex 공격, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 플로리다·앨라배마·푸에르토리코에서 병원 28곳을 운영하는 Orlando Health는 12월 20일 일부 전산 시스템과 전화가 사이버 사고의 영향을 받았다고 밝혔습니다. [보도]
- 같은 계열인 앨라배마주 Baptist Health도 영향을 받았습니다. 12월 24일 사이버 공격임을 인정했고, 환자 정보 접근 여부는 공개하지 않았습니다. [보도]

## 2. 공격 기법

- 병원은 일부 시스템을 AI 기반 해킹 도구 Artex로부터 방어하는 중이며 예방 차원에서 일부 시스템을 내렸다고 밝혔습니다. [보도] ([ClickOrlando(WKMG), Orlando Health confirms cyberattack from A.I.-powered hacking tool (2026.12)](https://www.clickorlando.com/news/local/2026/12/25/orlando-health-confirms-cyberattack-from-ai-powered-hacking-tool/))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([The HIPAA Journal, Orlando Health Discloses Cyber Incident Affecting Florida and Alabama Hospitals (2026.12)](https://www.hipaajournal.com/orlando-health-cyber-incident/))
- 찾아본 곳: The HIPAA Journal, ClickOrlando(WKMG).

## 3. 재발 방지 점검 포인트

- **자동화 공격 대비:** AI 도구는 노출된 취약점을 빠르게 훑으므로 외부 접점 목록을 줄이고 치명 취약점은 당일 조치합니다. (추정 경로 기준)
- **진료 연속성:** 전자 시스템과 전화가 함께 멈춰도 종이 기록과 예비 통신으로 진료를 이어 가는 훈련을 정기적으로 합니다.

## 참고 자료

- The HIPAA Journal, Orlando Health Discloses Cyber Incident Affecting Florida and Alabama Hospitals (2026.12.23): https://www.hipaajournal.com/orlando-health-cyber-incident/
- ClickOrlando(WKMG), Orlando Health confirms cyberattack from A.I.-powered hacking tool (2026.12.24): https://www.clickorlando.com/news/local/2026/12/25/orlando-health-confirms-cyberattack-from-ai-powered-hacking-tool/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
