# [사고 기록] Eurostar (국제 고속철도, 영국·프랑스)

> 한 줄 요약: 승객 이름·이메일·12월 여정, 일부 생년월일. 운영팀이 쓰는 외부 업체 앱 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1219-EUROSTAR |
| 대상 | Eurostar (국제 고속철도, 영국·프랑스) |
| 구분 | 해외 |
| 발생일 | 12.17 탐지 |
| 공개일 | 12.19 |
| 유형 | 정보 유출 |
| 피해 | 승객 이름·이메일·12월 여정, 일부 생년월일 |
| 원인 | 운영팀이 쓰는 외부 업체 앱 침해, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- Eurostar는 12.17 운영팀이 쓰는 외부 업체 앱에서 비인가 활동을 탐지했고, 12.19 보도자료로 알렸습니다. [보도]
- 이름·이메일과 12월 여정(날짜·구간·예약번호·좌석)이 노출됐을 수 있고, 일부는 전화번호·생년월일·이동 지원 요청도 포함됩니다. [보도]
- 회사는 결제·여권·비밀번호 정보는 유출되지 않았다고 밝혔고, 업체 이름과 피해 인원은 공개하지 않았습니다. [보도]

## 2. 공격 기법

- 자사 시스템이 아니라 외부 업체가 제공한 앱을 통해 고객 자료에 접근했습니다. [보도] ([BleepingComputer, European railway operator Eurostar discloses data breach (2026.12)](https://www.bleepingcomputer.com/news/security/european-railway-operator-eurostar-discloses-data-breach/))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([BleepingComputer, European railway operator Eurostar discloses data breach (2026.12)](https://www.bleepingcomputer.com/news/security/european-railway-operator-eurostar-discloses-data-breach/))
- 찾아본 곳: BleepingComputer, The Record.

## 3. 재발 방지 점검 포인트

- **위탁사 데이터 최소화:** 외부 업체에 넘기는 고객 항목을 업무에 꼭 필요한 것으로 줄이고, 끝난 데이터는 삭제 확인서를 받습니다.
- **위탁사 접근 통제:** 외부 업체 시스템의 조회 권한을 업무 단위로 나누고, 대량 내려받기가 생기면 우리 쪽에도 알림이 오게 계약에 넣습니다.
- **후속 사칭 대비:** 유출된 예약·주문 정보로 사칭 메시지가 오므로, 결제는 공식 앱 밖에서 요구하지 않는다고 고객에게 먼저 알립니다.

## 참고 자료

- BleepingComputer, European railway operator Eurostar discloses data breach (2026.12.21): https://www.bleepingcomputer.com/news/security/european-railway-operator-eurostar-discloses-data-breach/
- The Record, Eurostar cyberattack report (2026.12.21): https://therecord.media/eurostar-cyberattack-europe-trains

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
