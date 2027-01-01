# [사고 기록] 아르헨티나 국방부·육군 (메일 서버, 아르헨티나)

> 한 줄 요약: 국방장관·육군참모총장 등 메일 계정 7개, 약 20GB 반출 보도. 정상 비밀번호로 VPN 원격 접속.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1229-ARGENTINA-DEFENSE |
| 대상 | 아르헨티나 국방부·육군 (메일 서버, 아르헨티나) |
| 구분 | 해외 |
| 발생일 | 12.16 |
| 공개일 | 12.29 |
| 유형 | 계정 탈취 |
| 피해 | 국방장관·육군참모총장 등 메일 계정 7개, 약 20GB 반출 보도 |
| 원인 | 정상 비밀번호로 VPN 원격 접속 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 12.16: 군 고위 간부의 메일함이 먼저 뚫렸습니다. 12.23~12.24 다시 접근이 있었습니다. [보도]
- 계정 7개를 정지하고 VPN 포털을 닫았습니다. 군 내부 문건을 근거로 한 보도이며 공식 발표는 없습니다. [보도]
- 공격자라는 이들은 19GB와 인사 기록 14만 4천 건을 가졌다고 했습니다. 확인되지 않았습니다. [주장]

## 2. 공격 기법

- 공격자는 맞는 비밀번호로 VPN에 들어왔습니다. 접속지는 프랑스로 나왔습니다. 비밀번호를 얻은 방법은 미공개입니다. [보도] ([Perfil, 아르헨티나 국방부 사이버 공격 의혹 (2026.12.29)](https://www.perfil.com/actualidad/el-ministerio-de-defensa-denuncio-un-presunto-ciberataque-donde-fue-vulnerado-el-correo-del-ministro-carlos-presti-aJlOc3P0efWi))
- 찾아본 곳: Perfil, Canal 26(Infobae·Clarín 인용).

## 3. 재발 방지 점검 포인트

- **VPN:** 원격 접속과 메일에 MFA를 걸고 평소와 다른 나라의 접속을 막습니다.
- **메일 반출:** 메일함 전체를 내려받는 동작에 경보를 겁니다.

## 참고 자료

- Perfil, 아르헨티나 국방부 사이버 공격 의혹 (2026.12.29): https://www.perfil.com/actualidad/el-ministerio-de-defensa-denuncio-un-presunto-ciberataque-donde-fue-vulnerado-el-correo-del-ministro-carlos-presti-aJlOc3P0efWi
- Canal 26, 국방부 계정 7개 정지·20GB 전송 (2026.12.29): https://canal26.com/politica/2026/12/29/alerta-por-un-posible-hackeo-en-el-ministerio-de-defensa-7-cuentas-deshabilitadas-y-20-gb-de-informacion-transferida

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
