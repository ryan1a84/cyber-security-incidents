# [사고 기록] 바이킹 라인 (여객선사, 핀란드)

> 한 줄 요약: 면세품 사전주문을 맡은 위탁사가 뚫려 일부 승객의 주문·차량 정보 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0312-VIKING-LINE |
| 대상 | 바이킹 라인 (여객선사, 핀란드) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.12 |
| 유형 | 정보 유출 |
| 피해 | 면세품 사전주문 고객의 주문 금액·차량 정보 유출 |
| 원인 | 사전주문 서비스 위탁사 침해 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 핀란드 여객선사 바이킹 라인이 3월 12일 일부 승객 정보 유출을 알렸습니다 [공식].
- 차량 탑승 고객의 면세품 사전주문 정보만 해당하며, 핀란드 당국에 신고했습니다 [공식].

## 2. 공격 기법

- 침해는 면세품 사전주문·예약을 처리하는 위탁사에서 일어났고, 회사는 이 위탁사·당국과 함께 조사 중이라고 했습니다. [공식] ([TV4(TT), Viking Line drabbat av dataintrång (2026.3)](https://www.tv4.se/artikel/tt-260312-vikingline1-0abc22cb/viking-line-drabbat-av-dataintrang))
- 유출 항목은 주문 금액과 주문이 연결된 차량 정보이며 카드 정보는 유출되지 않은 것으로 본다고 했습니다. [공식] ([TV4(TT), Viking Line drabbat av dataintrång (2026.3)](https://www.tv4.se/artikel/tt-260312-vikingline1-0abc22cb/viking-line-drabbat-av-dataintrang))
- "bytetobreach"라는 공격자가 차량 등록·결제 거래 기록을 가져갔다고 주장했으나 회사는 확인하지 않았습니다. [주장] ([teiss, Viking Line confirms data breach linked to third-party supplier (2026.3)](https://www.teiss.co.uk/news/viking-line-confirms-data-breach-linked-to-third-party-supplier-17210))

## 3. 재발 방지 점검 포인트

- **위탁 서비스 접근:** 사전주문 위탁사가 쓰는 계정·API 키 권한과 접속 기록을 계약 조건으로 점검합니다.
- **피해 줄이기:** 위탁사에 넘기는 고객 정보를 주문 처리에 꼭 필요한 항목으로 줄입니다.

## 참고 자료

- TV4(TT), Viking Line drabbat av dataintrång (2026.3.12): https://www.tv4.se/artikel/tt-260312-vikingline1-0abc22cb/viking-line-drabbat-av-dataintrang
- teiss, Viking Line confirms data breach linked to third-party supplier (2026.3): https://www.teiss.co.uk/news/viking-line-confirms-data-breach-linked-to-third-party-supplier-17210

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
