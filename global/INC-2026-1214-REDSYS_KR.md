# [사고 기록] Redsys (전자상거래 결제망, 스페인)

> 한 줄 요약: 카드 약 50만 장 번호·유효기간·CVV 노출 가능성. 온라인 결제 게이트웨이 침입, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1214-REDSYS |
| 대상 | Redsys (전자상거래 결제망, 스페인) |
| 구분 | 해외 |
| 발생일 | 11.30 탐지 |
| 공개일 | 12.14 |
| 유형 | 정보 유출 |
| 피해 | 카드 약 50만 장 번호·유효기간·CVV 노출 가능성 |
| 원인 | 온라인 결제 게이트웨이 침입, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 스페인 결제망 운영사 Redsys가 11.30 전자상거래 결제 시스템 공격을 탐지했고 12.14 공개했습니다. [보도]
- 온라인몰에서 손으로 입력한 카드 약 50만 장(스페인 발급 39만 7천 장, 해외 10만 3천 장)의 번호·유효기간·CVV가 노출됐을 수 있습니다. 카드 소유자 이름은 제외됩니다. [보도]
- 스페인 중앙은행은 은행들에 피해 고객 확인을 요구했고, 소비자단체 OCU는 공개까지 14일이 걸린 점을 조사해 달라고 감독기관에 요청했습니다. [보도]

## 2. 공격 기법

- 저장된 카드가 아니라 결제창에 직접 입력한 카드가 대상이어서 결제 처리 구간이 노출된 것으로 보입니다. [추정] ([Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12)](https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html))
- 침투 방법·취약점 종류는 미공개입니다. [추정] ([Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12)](https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html))
- 찾아본 곳: Andalucía Información, Zamora News.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 고객 DB 대량 조회·내려받기 임계치 경보와 외부 접속 계정·세션 재발급을 먼저 적용합니다.
- **카드 인증값 미저장:** CVV는 승인 뒤 어떤 형태로도 남기지 말고, 메모리·로그에 남는 구간까지 점검합니다.
- **부정 결제 감시:** 노출된 카드 목록을 카드사에 바로 넘겨 교체하고 비대면 결제 이상 거래 기준을 올립니다.

## 참고 자료

- Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12.24): https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html
- Zamora News, De Redsys a Renfe, Hacienda, Aena o SEUR: la oleada de ciberataques (2026.12.21): https://www.zamoranews.com/internacional/redsys-renfe-hacienda-aena-seur-oleada-ciberataques-que-pone-alerta-millones-espanoles/20261221102038427820.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
