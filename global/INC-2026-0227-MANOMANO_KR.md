# [사고 기록] ManoMano (프랑스)

> 한 줄 요약: 고객 이름·연락처·상담 내역 유출, 3,780만 건은 주장. 고객센터 위탁사 상담원 계정 탈취.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0227-MANOMANO |
| 대상 | ManoMano (프랑스) |
| 구분 | 해외 |
| 발생일 | 1월 |
| 공개일 | 2.27 |
| 유형 | 정보 유출 |
| 피해 | 고객 이름·연락처·상담 내역 유출, 3,780만 건은 주장 |
| 원인 | 고객센터 위탁사 상담원 계정 탈취 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 유럽 DIY 온라인몰 ManoMano가 고객센터 위탁사 상담원 계정에서 고객 데이터가 불법 추출됐다고 고객에게 알렸습니다 [공식]. 회사는 규모를 밝히지 않았고, 해킹 포럼에서는 3,780만 계정·상담 티켓 93.5만 건이라는 주장이 나왔습니다 [주장].

## 2. 공격 기법

- ManoMano는 '하청업체 상담원 한 명의 계정에서 불법 데이터 추출이 이뤄졌다'며, 문제를 발견한 날 해당 계정을 막았다고 밝혔습니다. [공식] ([The Register, French DIY etailer ManoMano admits customer data stolen (2026.2)](https://www.theregister.com/2026/02/27/manomano_breach/))
- 1월에 고객센터 위탁사가 공격받았다는 통보를 받았습니다. 유출 항목은 이름·이메일·전화번호·상담 내역이고 비밀번호는 해당이 없다고 했습니다. [공식] ([The Register, French DIY etailer ManoMano admits customer data stolen (2026.2)](https://www.theregister.com/2026/02/27/manomano_breach/))
- Zendesk가 경로로 거론됐지만 Zendesk는 '자사 플랫폼 밖에서 일어난 계정 탈취 건'이라며 플랫폼 침해를 부인했습니다. [보도] ([The Register, French DIY etailer ManoMano admits customer data stolen (2026.2)](https://www.theregister.com/2026/02/27/manomano_breach/))
- 'Indra'라는 이용자가 프랑스·스페인·이탈리아·독일·영국 고객 3,780만 계정(약 43GB)과 첨부파일 1.35만 개를 가졌다고 주장했습니다. [주장] ([The Register, French DIY etailer ManoMano admits customer data stolen (2026.2)](https://www.theregister.com/2026/02/27/manomano_breach/))

## 3. 재발 방지 점검 포인트

- **위탁사 계정:** 고객센터 위탁 상담원 계정에도 피싱 방지형 MFA와 접속 IP 제한을 계약 조건으로 겁니다.
- **조회 범위:** 상담원 한 명이 고객 전체를 내려받을 수 없게 티켓·고객 조회 건수와 내보내기를 제한하고 경보를 겁니다.
- **피해 줄이기:** 상담 기록에 남는 개인정보·첨부파일은 보관 기간을 정해 지웁니다.

## 참고 자료

- The Register, French DIY etailer ManoMano admits customer data stolen (2026.2): https://www.theregister.com/2026/02/27/manomano_breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
