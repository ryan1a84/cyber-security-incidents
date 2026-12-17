# [사고 기록] 에릭슨 미국 법인 (미국)

> 한 줄 요약: 1만 5,661명 SSN·신분증·카드 번호. 개인정보를 맡긴 위탁사가 뚫림.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0309-ERICSSON-US |
| 대상 | 에릭슨 미국 법인 (미국) |
| 구분 | 해외 |
| 발생일 | 2025.4.17 |
| 공개일 | 3.9 |
| 유형 | 정보 유출 |
| 피해 | 임직원·고객 1.5만여 명 SSN·신분증·카드 번호 |
| 원인 | 개인정보 보관 위탁사 침해, 수법 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 에릭슨 미국 법인(Ericsson Inc.)이 3월 9일 통지문과 캘리포니아 법무장관 신고로 사고를 알렸습니다 [공식].
- 임직원·고객 개인정보를 보관하던 서비스 위탁사가 2025년 4월 침해됐고, 메인주 신고 기준 1만 5,661명이 대상입니다 [공식].
- 탐지(2025.4.28)부터 데이터 검토 완료(2026.2.23)까지 10개월이 걸렸습니다 [공식].

## 2. 공격 기법

- 2025년 4월 17~22일 위탁사가 보관하던 파일 일부가 무단 열람·반출됐을 수 있다고 밝혔습니다. [공식] ([BleepingComputer, Ericsson US discloses data breach after service provider hack (2026.3)](https://www.bleepingcomputer.com/news/security/ericsson-us-discloses-data-breach-after-service-provider-hack/))
- 유출 항목엔 이름·주소·SSN·운전면허·여권 등 신분증 번호, 계좌·카드 번호, 의료 정보, 생년월일이 들어 있습니다. [공식] ([BleepingComputer, Ericsson US discloses data breach after service provider hack (2026.3)](https://www.bleepingcomputer.com/news/security/ericsson-us-discloses-data-breach-after-service-provider-hack/))
- 위탁사 이름과 침투 수법은 공개되지 않았고, 범행을 주장한 조직도 없습니다. [보도] ([BleepingComputer, Ericsson US discloses data breach after service provider hack (2026.3)](https://www.bleepingcomputer.com/news/security/ericsson-us-discloses-data-breach-after-service-provider-hack/))

## 3. 재발 방지 점검 포인트

- **위탁사 보관 데이터:** 위탁사에 넘기는 개인정보를 업무에 꼭 필요한 항목으로 줄이고 보관 기간을 계약에 못 박습니다.
- **위탁사 사고 통보:** 위탁사가 침해를 알게 되면 정해진 기한 안에 알리도록 계약하고, 영향 범위 분석을 함께 진행합니다.
- **통지 지연:** 탐지부터 통지까지 10개월 걸린 사례로, 위탁사 데이터 목록을 미리 갖춰 영향 분석 시간을 줄입니다.

## 참고 자료

- BleepingComputer, Ericsson US discloses data breach after service provider hack (2026.3.9): https://www.bleepingcomputer.com/news/security/ericsson-us-discloses-data-breach-after-service-provider-hack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
