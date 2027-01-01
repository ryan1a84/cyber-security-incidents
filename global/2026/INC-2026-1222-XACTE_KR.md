# [사고 기록] Xacte (의사 진료비 청구 플랫폼, 퀘벡주, 캐나다)

> 한 줄 요약: 의사 9천여 명이 쓰는 청구 플랫폼 중단, 지급 지연. 사이버 사고 뒤 접속 차단, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1222-XACTE |
| 대상 | Xacte (의사 진료비 청구 플랫폼, 퀘벡주, 캐나다) |
| 구분 | 해외 |
| 발생일 | 12.15 |
| 공개일 | 12.22 |
| 유형 | 서비스 중단 |
| 피해 | 의사 9천여 명이 쓰는 청구 플랫폼 중단, 지급 지연 |
| 원인 | 사이버 사고 뒤 접속 차단, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 퀘벡 의사 9,000여 명이 쓰는 진료비 청구 플랫폼 Xacte가 12월 15일 사이버 공격을 받아 일주일 넘게 멈췄습니다. [보도]
- 일부 의사는 진료비를 제때 받지 못하고 있으며 회사는 12월 29일 전에는 복구가 어렵다고 알렸습니다. 주 건강보험공단 RAMQ는 자체 시스템은 침해되지 않았다고 밝혔습니다. [보도]
- 건강보험번호 등 환자 정보가 위험할 수 있다는 우려가 나왔으나 유출 여부는 공개되지 않았습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([98.5 Montréal, Cybersécurité : des médecins craignent pour les données de leurs patients (2026.12)](https://www.985fm.ca/balados/640009/episode/823797/cybersecurite-des-medecins-craignent-pour-les-donnees-de-leurs-patients))
- 찾아본 곳: 98.5 Montréal, Montreal Gazette(Beloud), AV Resilience Consulting.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 청구 자료에 든 건강보험번호가 외부로 나갔는지 전송 로그부터 확인합니다.
- **청구 경로 이중화:** 의원은 플랫폼이 멈출 때 건강보험공단에 직접 청구할 수 있는 절차를 준비합니다.

## 참고 자료

- 98.5 Montréal, Cybersécurité : des médecins craignent pour les données de leurs patients (2026.12.22): https://www.985fm.ca/balados/640009/episode/823797/cybersecurite-des-medecins-craignent-pour-les-donnees-de-leurs-patients
- Montreal Gazette(Beloud), Quebec medical billing website still shut down a week after cyberattack (2026.12.22): https://www.beloud.com/news/153793973
- AV Resilience Consulting, Québec medical billing platform Xacte remains unavailable after cybersecurity incident (2026.12.23): https://www.avresilienceconsulting.com/qubec-medical-billing-platform-xacte-remains-unavailable-after-cybersecurity-incident-895968

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
