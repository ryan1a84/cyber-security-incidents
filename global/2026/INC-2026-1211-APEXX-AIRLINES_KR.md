# [사고 기록] APEXX Global 경유 항공사 (Ryanair·Jet2·Virgin Atlantic) (영국·아일랜드)

> 한 줄 요약: Ryanair 약 50만 명, Jet2 약 7.5만 명 등. 결제 대행사 APEXX Global 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1211-APEXX-AIRLINES |
| 대상 | APEXX Global 경유 항공사 (Ryanair·Jet2·Virgin Atlantic) (영국·아일랜드) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.11 |
| 유형 | 공급망 |
| 피해 | Ryanair 약 50만 명, Jet2 약 7.5만 명 등 |
| 원인 | 결제 대행사 APEXX Global 침해, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 런던 결제 업체 APEXX Global 침해로 Ryanair·Jet2·Virgin Atlantic 고객 정보가 함께 나갔습니다 [보도].
- Ryanair는 자사 IT가 아니라 APEXX 시스템에서 난 사고라고 밝혔습니다 [공식].

## 2. 공격 기법

- Ryanair 승객 약 50만 명의 이름·연락처·예약 번호가 나갔고 결제 정보는 빠졌습니다. 회사는 'APEXX 시스템 안에서 일어난 일'이라고 했습니다. [공식] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))
- Jet2는 약 7.5만 명(BBC 인용)이 영향을 받았고 20여 명은 결제 정보까지 포함됐습니다. Virgin Atlantic은 거래의 1% 미만만 APEXX를 써 약 100명입니다. [보도] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))
- APEXX가 어떻게 뚫렸는지는 미공개입니다. 찾아본 곳: SecurityWeek(Reuters·BBC 인용). [보도] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))

## 3. 재발 방지 점검 포인트

- **결제 대행사:** 결제 대행사에 넘기는 예약·연락처 항목을 결제 처리에 필요한 범위로 줄입니다.
- **협력사 사고 통보:** 계약에 침해 통보 기한과 영향 고객 목록 제공 의무를 넣습니다.

## 참고 자료

- SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12.14): https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
