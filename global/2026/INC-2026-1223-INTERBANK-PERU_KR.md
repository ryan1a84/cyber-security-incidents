# [사고 기록] Interbank (은행, 페루)

> 한 줄 요약: 12.20 은행 채널 접속 중단, 이용자 수 미공개. AI를 활용한 위협 탐지 뒤 채널 자체 차단, 상세 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-INTERBANK-PERU |
| 대상 | Interbank (은행, 페루) |
| 구분 | 해외 |
| 발생일 | 12.20 |
| 공개일 | 12.23 |
| 유형 | 서비스 중단 |
| 피해 | 12.20 은행 채널 접속 중단, 이용자 수 미공개 |
| 원인 | AI를 활용한 위협 탐지 뒤 채널 자체 차단, 상세 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12.20 Interbank 고객이 은행 채널을 정상적으로 이용하지 못했습니다. 은행은 처음에 예방 작업이라고 안내했습니다. [보도]
- 이후 AI를 활용한 디지털 위협을 시스템에서 탐지해 스스로 채널을 껐다고 밝히고, 설명이 늦은 점을 사과했습니다. [보도]
- 은행은 계좌와 금융상품은 안전하다고 밝혔습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Gestión, Interbank revela que apagó sus canales tras detectar ciberataque potenciado por IA (2026.12)](https://gestion.pe/tu-dinero/finanzas-personales/interbank-revela-que-apago-sus-canales-tras-detectar-ciberataque-potenciado-por-ia-noticia/))
- 찾아본 곳: Gestión.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 차단 전후의 관리자 계정과 거래 키 사용 기록을 대조해 침투 범위를 확인합니다.
- **사고 안내 문구 준비:** 공격 때문에 채널을 끄면 정기 점검이라고 하지 말고 사실과 대체 이용 방법을 바로 알립니다.
- **부분 차단 설계:** 카드 결제·ATM처럼 꼭 필요한 기능은 따로 살려 둘 수 있게 채널을 나눕니다.

## 참고 자료

- Gestión, Interbank revela que apagó sus canales tras detectar ciberataque potenciado por IA (2026.12.23): https://gestion.pe/tu-dinero/finanzas-personales/interbank-revela-que-apago-sus-canales-tras-detectar-ciberataque-potenciado-por-ia-noticia/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
