# [사고 기록] Bazaarvoice 경유 리테일러 (HEMA·dm·Noel Leeming 등) (네덜란드·독일 등)

> 한 줄 요약: HEMA 약 50만 명 등(이름·거주지·이메일). 리뷰 요청 메일 발송 SaaS 업체 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1201-BAZAARVOICE |
| 대상 | Bazaarvoice 경유 리테일러 (HEMA·dm·Noel Leeming 등) (네덜란드·독일 등) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.1 |
| 유형 | 공급망 |
| 피해 | HEMA 약 50만 명 등(이름·거주지·이메일) |
| 원인 | 리뷰 요청 메일 발송 SaaS 업체 침해 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 네덜란드 HEMA가 구매 후기 요청 메일을 보내는 미국 업체 Bazaarvoice 해킹으로 고객 약 50만 명 정보가 유출됐다고 알렸습니다 [공식].
- 독일 dm, 뉴질랜드 Noel Leeming도 피해를 확인했습니다 [보도].

## 2. 공격 기법

- HEMA 유출 데이터는 9월 10일~10월 22일 온라인 주문 고객의 이름, 거주지, 이메일입니다. 비밀번호와 결제 정보는 없습니다. [공식] ([NL Times, Hack at HEMA supplier exposes personal data of 500,000 customers (2026.12)](https://nltimes.nl/2026/12/01/hack-hema-supplier-exposes-personal-data-500000-customers))
- Bazaarvoice는 시스템을 내렸고, 해킹 시점과 방법은 밝히지 않았습니다. [보도] ([NL Times, Hack at HEMA supplier exposes personal data of 500,000 customers (2026.12)](https://nltimes.nl/2026/12/01/hack-hema-supplier-exposes-personal-data-500000-customers))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: NL Times, 보안 매체 검색. [보도] ([NL Times, Hack at HEMA supplier exposes personal data of 500,000 customers (2026.12)](https://nltimes.nl/2026/12/01/hack-hema-supplier-exposes-personal-data-500000-customers))

## 3. 재발 방지 점검 포인트

- **리뷰 SaaS:** 후기 요청 메일 업체에 넘기는 주문 정보를 메일 발송에 필요한 항목으로 줄입니다.
- **피싱 대비:** 유출 고객에게 회사 사칭 메일을 경고하고 발신 도메인 인증(DMARC)을 점검합니다.

## 참고 자료

- NL Times, Hack at HEMA supplier exposes personal data of 500,000 customers (2026.12.1): https://nltimes.nl/2026/12/01/hack-hema-supplier-exposes-personal-data-500000-customers

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
