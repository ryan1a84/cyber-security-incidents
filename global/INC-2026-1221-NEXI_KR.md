# [사고 기록] Nexi (결제 대행, 이탈리아)

> 한 줄 요약: 거래·카드 정보 유출, 일부 CVV 포함(규모 미공개). 사내 시스템 1곳 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-NEXI |
| 대상 | Nexi (결제 대행, 이탈리아) |
| 구분 | 해외 |
| 발생일 | 12.10 탐지 |
| 공개일 | 12.21 |
| 유형 | 정보 유출 |
| 피해 | 거래·카드 정보 유출, 일부 CVV 포함(규모 미공개) |
| 원인 | 사내 시스템 1곳 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- Nexi는 12.10 시스템 1곳의 무단 접근을 탐지했고 12.21 공지로 알렸습니다. [보도]
- 거래 내역과 카드 정보가 유출됐고, 일부는 CVV와 연락처도 포함됩니다. 회사는 유출이 거의 확실하다고 밝혔습니다. [보도]
- 감독기관과 카드 브랜드사에 신고하고 부정 거래 감시를 강화했으며, 확인된 부정 사용은 없다고 밝혔습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Tom's Hardware Italia, Nexi conferma il furto di dati delle carte, inclusi alcuni CVV (2026.12)](https://www.tomshw.it/altro/nexi-conferma-il-furto-di-dati-delle-carte-inclusi-alcuni-cvv))
- 찾아본 곳: Tom's Hardware Italia, Punto Informatico.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 고객 DB 대량 조회·내려받기 임계치 경보와 외부 접속 계정·세션 재발급을 먼저 적용합니다.
- **카드 인증값 미저장:** CVV는 승인 뒤 어떤 형태로도 남기지 말고, 메모리·로그에 남는 구간까지 점검합니다.
- **부정 결제 감시:** 노출된 카드 목록을 카드사에 바로 넘겨 교체하고 비대면 결제 이상 거래 기준을 올립니다.

## 참고 자료

- Tom's Hardware Italia, Nexi conferma il furto di dati delle carte, inclusi alcuni CVV (2026.12.24): https://www.tomshw.it/altro/nexi-conferma-il-furto-di-dati-delle-carte-inclusi-alcuni-cvv
- Punto Informatico, Attacco a Nexi: rubati anche alcuni dati delle carte (CVV) (2026.12.24): https://www.punto-informatico.it/attacco-nexi-rubati-dati-carte-cvv/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
