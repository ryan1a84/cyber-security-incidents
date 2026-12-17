# [사고 기록] Wellington IT 경유 아일랜드 신협 약 40곳 (아일랜드)

> 한 줄 요약: 회원이 저장한 수취인 계좌정보(IBAN·주소 등). 공급사 온라인 뱅킹 플랫폼 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1117-WELLINGTON-IT |
| 대상 | Wellington IT 경유 아일랜드 신협 약 40곳 (아일랜드) |
| 구분 | 해외 |
| 발생일 | 10.2~10.4 |
| 공개일 | 11.17 |
| 유형 | 공급망 |
| 피해 | 회원이 저장한 수취인 계좌정보(IBAN·주소 등) |
| 원인 | 공급사 온라인 뱅킹 플랫폼 취약점 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 아일랜드 신협 약 40곳(전체의 약 4분의 1)이 쓰는 온라인 뱅킹 공급사 Wellington IT가 뚫려 회원이 저장한 수취인 정보가 노출됐습니다 [공식].
- 비밀번호·PIN·로그인 정보와 계좌 잔고는 영향이 없다고 했습니다 [공식]. 장관은 통지가 늦었다고 비판했습니다.

## 2. 공격 기법

- 공격자는 10월 2~4일 공급사 온라인 뱅킹 플랫폼의 취약점을 악용했고, 취약점은 10월 6일 막혔습니다. [보도] ([The Register, Cyberattack on service provider exposes payee data at 40 Irish credit unions (2026.11)](https://www.theregister.com/security/2026/11/19/cyberattack-on-service-provider-exposes-payee-data-at-40-irish-credit-unions/5310979))
- 노출 항목은 수취인 이름·별칭, BIC, IBAN, 결제 참조, 수취인 주소이고 이를 만든 회원과 연결됩니다. [공식] ([The Register, Cyberattack on service provider exposes payee data at 40 Irish credit unions (2026.11)](https://www.theregister.com/security/2026/11/19/cyberattack-on-service-provider-exposes-payee-data-at-40-irish-credit-unions/5310979))
- 수취인 정보가 회원과 연결돼 나온 점에서 다른 회원 레코드를 조회할 수 있는 인가 결함으로 봤습니다. 취약점 종류는 공개되지 않았습니다. [추정]

## 3. 재발 방지 점검 포인트

- **수취인 API:** 조회 요청의 회원 ID와 세션 회원이 같은지 서버에서 검증합니다. (추정 경로 기준)
- **이상 조회:** 한 세션이 여러 회원의 수취인 목록을 읽으면 차단합니다.
- **통지:** 공급사가 고객 금융기관에 침해를 바로 알리도록 계약 기한을 둡니다.

## 참고 자료

- The Register, Cyberattack on service provider exposes payee data at 40 Irish credit unions (2026.11.19): https://www.theregister.com/security/2026/11/19/cyberattack-on-service-provider-exposes-payee-data-at-40-irish-credit-unions/5310979

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
