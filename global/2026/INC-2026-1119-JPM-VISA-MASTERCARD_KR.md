# [사고 기록] JPMorgan·Visa·Mastercard (미국)

> 한 줄 요약: JPM 고객 이메일 1.6만여 건(보도) 등, 카드번호 영향 없음. 마케팅 데이터를 보관하던 외부 벤더 침해(N0n 게시).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1119-JPM-VISA-MASTERCARD |
| 대상 | JPMorgan·Visa·Mastercard (미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 11.19 |
| 유형 | 공급망 |
| 피해 | JPM 고객 이메일 1.6만여 건(보도) 등, 카드번호 영향 없음 |
| 원인 | 마케팅 데이터를 보관하던 외부 벤더 침해(N0n 게시) |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 갈취 그룹 N0n이 11월 16일 세 회사 데이터를 게시하자 세 회사 모두 외부 벤더 사고라고 확인했습니다 [공식].
- Reuters가 확인한 JPMorgan 관련 데이터에는 1.6만여 개 이메일이 있었습니다 [보도]. Visa·Mastercard는 카드번호 등 결제 정보는 영향이 없다고 했습니다 [공식].

## 2. 공격 기법

- JPMorgan은 서비스를 제공하는 일부 벤더가 공격을 받아 벤더가 보관하던 마케팅 데이터에 접근됐다고 밝혔습니다. [공식] ([SecurityWeek, JPMorgan, Visa, Mastercard Cite Third-Party Incidents Amid Data Leak (2026.11)](https://www.securityweek.com/jpmorgan-visa-mastercard-cite-third-party-incidents-amid-data-leak/))
- Visa는 아태 지역 제3자 서비스 업체 사고, Mastercard는 한 혜택 프로그램 카드 회원 일부의 이메일 노출이라고 밝혔습니다. [공식] ([SecurityWeek, JPMorgan, Visa, Mastercard Cite Third-Party Incidents Amid Data Leak (2026.11)](https://www.securityweek.com/jpmorgan-visa-mastercard-cite-third-party-incidents-amid-data-leak/))
- 세 회사 모두 벤더 이름과 침투 방법을 밝히지 않았습니다. 찾아본 곳: SecurityWeek, 보안 매체 검색. [보도] ([SecurityWeek, JPMorgan, Visa, Mastercard Cite Third-Party Incidents Amid Data Leak (2026.11)](https://www.securityweek.com/jpmorgan-visa-mastercard-cite-third-party-incidents-amid-data-leak/))

## 3. 재발 방지 점검 포인트

- **마케팅 벤더:** 벤더에 넘기는 고객 데이터를 캠페인에 필요한 항목으로 줄이고 보관 기한을 계약에 넣습니다.
- **벤더 목록:** 고객 데이터를 가진 마케팅 벤더 목록과 접근 계정을 정기적으로 정리합니다.

## 참고 자료

- SecurityWeek, JPMorgan, Visa, Mastercard Cite Third-Party Incidents Amid Data Leak (2026.11.20): https://www.securityweek.com/jpmorgan-visa-mastercard-cite-third-party-incidents-amid-data-leak/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
