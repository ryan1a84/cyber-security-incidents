# [사고 기록] Trezor (하드웨어 지갑, 물류사 ShipMonk 경유, 체코)

> 한 줄 요약: 물류 위탁사 ShipMonk가 Metabase 취약점으로 뚫려 Trezor 고객 1.37만 명 배송 정보 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0813-TREZOR-SHIPMONK |
| 대상 | Trezor (하드웨어 지갑, 물류사 ShipMonk 경유, 체코) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 8.13 |
| 유형 | 공급망 |
| 피해 | 고객 약 1.37만 명 이름·이메일·전화·배송지 |
| 원인 | 물류사 ShipMonk의 Metabase 취약점 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Trezor는 8월 13일 블로그로 물류 위탁사 ShipMonk 침해를 알렸습니다. 자사 시스템과 지갑 기기는 안전하다고 했습니다 [공식].
- 5월 10일~8월 8일 주문 고객 중 11,742명은 전체 항목, 1,947명은 일부 항목이 노출됐고, 미국·영국·스웨덴·콜롬비아·브라질·이탈리아·포르투갈 고객입니다 [공식].
- 같은 Metabase 경로로 Framework 고객 정보도 털렸습니다 [보도].

## 2. 공격 기법

- ShipMonk는 8월 10일 고객 데이터가 든 시스템에 무단 접근이 있었다고 Trezor에 알렸습니다. [공식] ([BleepingComputer, Trezor 고객 약 1.4만 명 침해 공개 (2026.8)](https://www.bleepingcomputer.com/news/security/trezor-discloses-data-breach-affecting-nearly-14-000-customers/))
- ShipMonk 통지문에 따르면 공격자는 외부 분석 플랫폼 Metabase의 취약점을 악용했고, Metabase는 8월 6일 ShipMonk에 통보한 뒤 패치했습니다. [보도] ([BleepingComputer, Trezor 고객 약 1.4만 명 침해 공개 (2026.8)](https://www.bleepingcomputer.com/news/security/trezor-discloses-data-breach-affecting-nearly-14-000-customers/))
- ShipMonk는 ShinyHunters로부터 협박 메일을 받았습니다. [보도] ([BleepingComputer, Trezor 고객 약 1.4만 명 침해 공개 (2026.8)](https://www.bleepingcomputer.com/news/security/trezor-discloses-data-breach-affecting-nearly-14-000-customers/))

## 3. 재발 방지 점검 포인트

- **물류 위탁:** 배송 위탁사에 넘기는 고객 정보는 주문 처리에 필요한 기간만 남기게 계약으로 정합니다.
- **피해 줄이기:** 가상자산 지갑 고객의 주소·연락처가 나가면 실물 협박·피싱 경고를 바로 보냅니다.

## 참고 자료

- BleepingComputer, Trezor discloses data breach affecting nearly 14,000 customers (2026.8.13): https://www.bleepingcomputer.com/news/security/trezor-discloses-data-breach-affecting-nearly-14-000-customers/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
