# [사고 기록] 바다호스주 의회 (지자체 공용 전산, 스페인)

> 한 줄 요약: 관내 지자체 전산 전체 중단 약 1주, 유출 여부 미공개. 사이버 공격 뒤 예방 차단, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-DIPUTACION-BADAJOZ |
| 대상 | 바다호스주 의회 (지자체 공용 전산, 스페인) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.21 |
| 유형 | 서비스 중단 |
| 피해 | 관내 지자체 전산 전체 중단 약 1주, 유출 여부 미공개 |
| 원인 | 사이버 공격 뒤 예방 차단, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 12.21: 주 의회가 공격을 알리고 지자체에 주는 전산 서비스를 모두 멈췄습니다. [보도]
- 비야프랑카 데 로스 바로스는 주민등록·전자민원·계약·회계가 멈춰 행정 기한을 늘렸습니다. [보도]
- 12.29: 지자체 서비스는 돌아왔습니다. 의회 전자민원과 세금 징수 기관은 복구 중입니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([La Portada de Extremadura, 바다호스주 의회 사이버 공격 (2026.12.21)](https://www.laportadadeextremadura.com/badajoz/provincia-badajoz-portada-extremadura/la-diputacion-de-badajoz-sufre-un-ciberataque-y-suspende-todos-los-servicios-informaticos-que-presta-a-los-ayuntamientos_10611_102.html))
- 찾아본 곳: La Portada de Extremadura, Onda Cero Sur, La Gaceta Independiente.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 상위 기관 전산에 기대는 지자체는 주민등록·민원 접수를 종이로 받을 절차를 둡니다.
- **분리:** 공용 전산은 지자체별로 나눠 한 곳씩 끊고 되살릴 수 있게 합니다.

## 참고 자료

- La Portada de Extremadura, 바다호스주 의회 사이버 공격 (2026.12.21): https://www.laportadadeextremadura.com/badajoz/provincia-badajoz-portada-extremadura/la-diputacion-de-badajoz-sufre-un-ciberataque-y-suspende-todos-los-servicios-informaticos-que-presta-a-los-ayuntamientos_10611_102.html
- Onda Cero Sur, 지자체 전산 복구 (2026.12.29): https://ondacerosur.es/2026/12/resuelto-ciberataque-a-la-diputacion-de-badajoz/
- La Gaceta Independiente, 비야프랑카 행정 기한 연장 (2026.12.29): https://lagacetaindependiente.com/2026/12/29/villafranca-de-los-barros-amplia-los-plazos-administrativos-tras-un-ciberataque-que-dejo-inoperativos-los-sistemas-municipales/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
