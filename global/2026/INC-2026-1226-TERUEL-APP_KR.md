# [사고 기록] 테루엘시 (시민 앱 Teruel Contigo, 스페인)

> 한 줄 요약: 앱 이용자 신원·연락처·비밀번호 유출, 규모 미공개. 앱 운영 업체 쪽 침해, 방법 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1226-TERUEL-APP |
| 대상 | 테루엘시 (시민 앱 Teruel Contigo, 스페인) |
| 구분 | 해외 |
| 발생일 | 2026.9 |
| 공개일 | 12.26 |
| 유형 | 정보 유출 |
| 피해 | 앱 이용자 신원·연락처·비밀번호 유출, 규모 미공개 |
| 원인 | 앱 운영 업체 쪽 침해, 방법 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 (추정) |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 9월에 침해가 있었습니다. 12.21 업체가 보안을 강화했다고 시에 알렸고, 시는 자세한 내용을 요구했습니다. [보도]
- 12.26 보도됐습니다. 시는 같은 비밀번호를 쓴 곳을 바꾸라고 했습니다. [보도]

## 2. 공격 기법

- 앱 정보를 다루는 업체가 조치를 알린 점으로 보아 업체 쪽 침해로 봅니다. 방법은 미공개입니다. [추정] ([Eco de Zaragoza, Teruel Contigo 앱 침해 (2026.12.26)](https://ecodezaragoza.tv/alerta-informatica-en-teruel-y-aragon-una-brecha-en-la-app-teruel-contigo-y-un-hackeo-en-telegram-ponen-en-aviso-a-las-instituciones/))
- 찾아본 곳: Eco de Zaragoza, Datos Filtrados.

## 3. 재발 방지 점검 포인트

- **위탁 앱:** 업체가 침해를 안 날부터 며칠 안에 시에 알릴지 계약에 적습니다. 이 건은 석 달 걸렸습니다.

## 참고 자료

- Eco de Zaragoza, Teruel Contigo 앱 침해 (2026.12.26): https://ecodezaragoza.tv/alerta-informatica-en-teruel-y-aragon-una-brecha-en-la-app-teruel-contigo-y-un-hackeo-en-telegram-ponen-en-aviso-a-las-instituciones/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
