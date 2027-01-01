# [사고 기록] 스페인 지방경찰 전산 업체 (베니타첼·비예나 이용, 스페인)

> 한 줄 요약: 지방경찰 민원인 신원·차량·과태료·신고 정보 유출 가능성, 규모 미공개. 지방경찰 소프트웨어 업체 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1230-SPAIN-LOCAL-POLICE-VENDOR |
| 대상 | 스페인 지방경찰 전산 업체 (베니타첼·비예나 이용, 스페인) |
| 구분 | 해외 |
| 발생일 | 12.10~12.22 |
| 공개일 | 12.30 |
| 유형 | 공급망 |
| 피해 | 지방경찰 민원인 신원·차량·과태료·신고 정보 유출 가능성, 규모 미공개 |
| 원인 | 지방경찰 소프트웨어 업체 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.10~12.22: 외부인이 업체 시스템에 접근했습니다. [공식]
- 12.30 베니타첼, 12.31 비예나 시청이 알렸습니다. 비예나는 전국 규모 사고라고 했습니다. [공식]
- 업체 이름은 두 공지 모두 밝히지 않았습니다. [공식]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [공식] ([베니타첼 시청, 지방경찰 전산 업체 보안 사고 안내 (스페인어) (2026.12.30)](https://elpoblenoudebenitatxell.com/es/aviso-informativo-incidente-de-seguridad-en-el-proveedor-informatico-de-la-policia-local/))
- 찾아본 곳: 베니타첼·비예나 시청 공지, Canfali.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경찰 업무 시스템을 외부 업체에 맡긴 기관은 업체의 원격 접속 기록을 요청합니다.
- **사칭 과태료:** 유출된 차량·과태료 정보로 만든 납부 문자에 대비해 공식 납부 경로만 안내합니다.

## 참고 자료

- 베니타첼 시청, 지방경찰 전산 업체 보안 사고 안내 (스페인어) (2026.12.30): https://elpoblenoudebenitatxell.com/es/aviso-informativo-incidente-de-seguridad-en-el-proveedor-informatico-de-la-policia-local/
- 비예나 시청, 전국 규모 업체 사고 안내 (스페인어) (2026.12.31): https://www.villena.es/noticia/el-ayuntamiento-de-villena-alerta-de-posibles-comunicaciones-fraudulentas-tras-un-incidente-de-seguridad-de-alcance-nacional-que-afecta-a-una-empresa-proveedora-de-servicios-informaticos-a-policias-lo/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
