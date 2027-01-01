# [사고 기록] 로잔시 (시 전산·홈페이지, 스위스)

> 한 줄 요약: 개인정보 유출 확인(인원·항목 미공개), 홈페이지·자전거 보관소 중단. 시 전산 사이버 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1228-LAUSANNE |
| 대상 | 로잔시 (시 전산·홈페이지, 스위스) |
| 구분 | 해외 |
| 발생일 | 12.27 |
| 공개일 | 12.28 |
| 유형 | 서비스 중단 |
| 피해 | 개인정보 유출 확인(인원·항목 미공개), 홈페이지·자전거 보관소 중단 |
| 원인 | 시 전산 사이버 공격, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-31 |

## 1. 사건 개요

- 12.27: 시 전산 부서가 공격을 탐지했습니다. 위기 대응반을 꾸렸습니다. [보도]
- 12.28: 시가 공격을 확인했습니다. 홈페이지가 열리지 않고 자전거 보관소 Velobox 이용이 막혔습니다. [보도]
- WASP라는 조직이 유출 사이트에 시를 올리고 약 2주 기한을 걸었습니다. [주장]
- 12.30: 시가 개인정보 유출을 확인하고 고소했습니다. 외부 접속은 모두 막았습니다. 경찰·소방·수도는 정상입니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Radio Lac, 로잔시 사이버 공격 (2026.12.28)](https://www.radiolac.ch/actualite/suisse/la-ville-de-lausanne-visee-par-une-attaque-informatique/))
- 찾아본 곳: Radio Lac(ATS), FrenchBreaches.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 시민 서비스와 내부 전산망이 나뉘어 있는지 확인합니다.
- **현장 설비:** 출입 장치는 서버가 멈춰도 열 수 있는 방법을 마련합니다.

## 참고 자료

- Radio Lac, 로잔시 사이버 공격 (2026.12.28): https://www.radiolac.ch/actualite/suisse/la-ville-de-lausanne-visee-par-une-attaque-informatique/
- FrenchBreaches, 로잔시 공격 확인 (2026.12.28): https://frenchbreaches.com/alertes/lausanne-cyberattaque-piratage-services-municipaux-my7iec0x2pi3bsknn7r
- cash.ch, 로잔시 자료 유출 확인 (2026.12.30): https://www.cash.ch/news/stadt-lausanne-bestatigt-datendiebstahl-nach-cyberangriff-995532

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
