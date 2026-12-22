# [사고 기록] 사이버스텝 (토레바, 일본)

> 한 줄 요약: 3만 1,730건. 물류 위탁사 침해, 위탁 끝난 데이터 잔존.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1126-CYBERSTEP-TOREBA |
| 대상 | 사이버스텝 (토레바, 일본) |
| 구분 | 해외 게임사 |
| 발생일 | 11.8 |
| 공개일 | 11.26 |
| 유형 | - |
| 피해 | 3만 1,730건 |
| 원인 | 물류 위탁사 침해, 위탁 끝난 데이터 잔존 |
| 피해 규모 | - |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 토레바: 물류사 오픈로지. 위탁이 끝난 지 4년 지난 배송 데이터가 그대로 남아 있었습니다.

## 2. 공격 기법

- 오픈로지 시스템 불법 접근은 11월 8~9일 발생, 11월 9일 경로를 차단했습니다. [공식] ([SmartScope, 오픈로지 불법 접근 정리 (2026.12.1)](https://smartscope.blog/blog/openlogi-unauthorized-access-leaks-recipient-names-addresses-phone-2026/))
- 11월 17일 제2보에서 2017.10~2024.11 출하 데이터까지 반출된 것으로 범위가 커졌습니다. [공식] ([GameBusiness.jp, 토레바 31,730건 유출 (2026.11.27)](https://www.gamebusiness.jp/article/2026/11/27/28887.html))
- 토레바 데이터는 위탁 기간(2019.8~2020.8) 배송분으로, 계약 종료 후에도 남아 있었습니다. [공식] ([GameBusiness.jp, 토레바 31,730건 유출 (2026.11.27)](https://www.gamebusiness.jp/article/2026/11/27/28887.html))
- 12월 1일 제3보에서 화주 계정·배송지 마스터도 반출 확인, 새 침입은 아니라고 밝혔습니다. [공식] ([LOGISTICS TODAY, 오픈로지 추가 조사 결과 (2026.12.2)](https://www.logi-today.com/1027766))
- 오픈로지는 침투 방식은 밝히지 않고 접근 통제·모니터링 강화만 언급했습니다. [보도] ([LOGISTICS TODAY, 오픈로지 추가 조사 결과 (2026.12.2)](https://www.logi-today.com/1027766))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 물류 위탁사의 화주 계정과 외부 접속 경로부터 점검합니다.
- **위탁 종료 데이터:** 물류 위탁이 끝나면 배송 데이터 파기 확인서를 받습니다.

## 참고 자료

- GameBusiness.jp, 토레바 31,730건 유출 (2026.11.27): https://www.gamebusiness.jp/article/2026/11/27/28887.html
- SmartScope, 오픈로지 불법 접근 정리 (2026.12.1): https://smartscope.blog/blog/openlogi-unauthorized-access-leaks-recipient-names-addresses-phone-2026/
- LOGISTICS TODAY, 오픈로지 추가 조사 결과 (2026.12.2): https://www.logi-today.com/1027766

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
