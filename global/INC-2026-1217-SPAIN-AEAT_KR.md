# [사고 기록] 스페인 국세청 AEAT (289 서식 도움 서비스, 스페인)

> 한 줄 요약: 납세번호와 연결된 이름·상호 대량 조회(규모 미공개). 유효한 대리인 인증서로 비인가 대량 조회.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-SPAIN-AEAT |
| 대상 | 스페인 국세청 AEAT (289 서식 도움 서비스, 스페인) |
| 구분 | 해외 |
| 발생일 | 12.4~9 |
| 공개일 | 12.17 |
| 유형 | 정보 유출 |
| 피해 | 납세번호와 연결된 이름·상호 대량 조회(규모 미공개) |
| 원인 | 유효한 대리인 인증서로 비인가 대량 조회 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-31 |

## 1. 사건 개요

- 12.4부터 12.9까지 국세청 웹사이트의 289 서식 도움 서비스에서 비인가 대량 조회가 있었고 12.17 공개됐습니다. [보도]
- 납세번호(NIF)를 넣으면 연결된 이름이나 상호가 나오는 기능이 쓰였습니다. 신고서·계좌·비밀번호는 조회되지 않았다고 밝혔습니다. [보도]
- 국세청은 해당 도움 서비스를 중단했습니다. [보도]
- 12.26: 새 무단 접근이 발견됐습니다. 이번에도 유효한 인증서가 쓰였고 이름뿐 아니라 세무상 주소와 생년월일까지 보였습니다. 해당 서식을 막고 12.29 공지를 갱신했습니다. 인원은 미공개입니다. [공식]

## 2. 공격 기법

- 세무 대리인의 유효한 전자 인증서로 조회했으며, 인증서는 도난된 것으로 의심됩니다. [보도] ([Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12)](https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html))
- 이미 알고 있는 납세번호를 넣어 실명을 확인하는 방식으로 대량 수집했습니다. [보도] ([Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12)](https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html))
- 찾아본 곳: Andalucía Información, Zamora News.

## 3. 재발 방지 점검 포인트

- **대량 조회 차단:** 조회 화면·API에 계정별 호출 한도와 순차 조회 탐지를 걸어 자동 수집을 막습니다.
- **공공 등록부 접근 관리:** 제휴 기관 인증서와 계정으로 하는 조회도 건수 한도와 이용 목적 확인을 둡니다.
- **인증서 도난 대응:** 대리인 인증서는 기기에 묶어 발급하고, 도난 의심 시 바로 폐기할 창구를 둡니다.

## 참고 자료

- Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12.24): https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html
- Zamora News, De Redsys a Renfe, Hacienda, Aena o SEUR: la oleada de ciberataques (2026.12.21): https://www.zamoranews.com/internacional/redsys-renfe-hacienda-aena-seur-oleada-ciberataques-que-pone-alerta-millones-espanoles/20261221102038427820.html
- 스페인 국세청, 12.17 공지 갱신 (2026.12.29): https://sede.agenciatributaria.gob.es/Sede/todas-noticias/2026/diciembre/29/actualizacion-aviso-17-diciembre-sobre-electronica.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
