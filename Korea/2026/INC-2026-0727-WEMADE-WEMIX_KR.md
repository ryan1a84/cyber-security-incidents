# [사고 기록] 위메이드 (위믹스재단 WEMIX$)

> 한 줄 요약: WEMIX$ 522만 개 부정 발행(약 77억 원), 브리지 중단. 2022년 업그레이드 때 initialize 2차 호출 접근 제한 누락.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0727-WEMADE-WEMIX |
| 대상 | 위메이드 (위믹스재단 WEMIX$) |
| 구분 | 국내 게임 |
| 발생일 | 7.26 |
| 공개일 | 7.27 |
| 유형 | - |
| 피해 | WEMIX$ 522만 개 부정 발행(약 77억 원), 브리지 중단 |
| 원인 | 2022년 업그레이드 때 initialize 2차 호출 접근 제한 누락 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 2022년 업그레이드 때 initialize 2차 호출 접근 제한 누락
- 7.26 18:17 DIOS·AMA 컨트랙트 관리자 주소 변경, 무단 발행 [공식]
- 약 72만 USDC.e와 3만여 WEMIX 외부 이전 [공식]
- 발행 권한 회수, 브리지·DEX·일부 게임 온체인 기능 중단 [공식]
- 초기 보도의 '관리자 키 탈취'는 7.30 재단 분석에서 접근 제한 누락으로 정정됐습니다 [공식].

## 2. 공격 기법

- 2022년 11월 3차 업그레이드 때 initialize 실행 제한이 1회에서 2회로 풀렸습니다. [공식] ([디지털투데이, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- 공격자는 2차 initialize로 관리자를 공격용 컨트랙트로 바꾸고 발행 권한을 얻었습니다. [공식] ([디지털투데이, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- 플래시론과 스왑을 9회 반복하며 AMA 교환과 DIOS 발행을 번갈아 악용했습니다. [공식] ([디지털투데이, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- DIOS·AMA는 WEMIX$ 정리 계획으로 폐기 예정인 미사용 컨트랙트였습니다. [공식] ([디지털투데이, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- 게임 토큰 가격 이상을 내부 모니터링이 먼저 잡아 공격 주소를 찾았습니다. [공식] ([디지털투데이, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- Chainlink CCIP 브리지와 Play Bridge를 Chainlink 협조로 멈췄습니다. [공식] ([디지털투데이, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- 심층 분석: [deep/INC-2026-0727-WEMADE-WEMIX_DEEP_KR.md](../../deep/2026/INC-2026-0727-WEMADE-WEMIX_DEEP_KR.md)

## 3. 재발 방지 점검 포인트

- **프록시 초기화:** 업그레이드 뒤 initialize가 다시 호출되지 않는지 검증합니다.
- **관리자 주소:** 컨트랙트 관리자 주소 변경을 실시간 경보로 받습니다.
- **미사용 컨트랙트:** 폐기 예정 컨트랙트의 관리자·발행 권한부터 회수합니다.
- 개발·운영·경영별 권고: [심층 분석 6장](../../deep/2026/INC-2026-0727-WEMADE-WEMIX_DEEP_KR.md#6-탐지재발-방지-권고)

## 참고 자료

- 블록미디어, 위믹스 스테이블코인 해킹…523만개 무단 발행에 네트워크 전면 중단 (2026.7.28): https://www.blockmedia.co.kr/archives/1121174
- 토요경제, 위메이드, 위믹스 2차 해킹 원인 공개…2022년 업그레이드 과정서 취약점 (2026.7.30): https://sateconomy.co.kr/news/view/1065599929696047
- CEO스코어데일리, 위믹스, 해킹 원인 드러났다…스마트컨트랙트 취약점 악용 (2026.7.31): https://www.ceoscoredaily.com/page/view/2026073111320482548
- 디지털투데이, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30): https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
