# [사고 기록] 닌텐도 오브 아메리카 (TinyPulse 직원 설문, 미국)

> 한 줄 요약: 일부 직원 내부 설문 내용 유출. 위탁 HR 설문 서비스(TinyPulse) 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0615-NINTENDO-TINYPULSE |
| 대상 | 닌텐도 오브 아메리카 (TinyPulse 직원 설문, 미국) |
| 구분 | 해외 게임사 |
| 발생일 | 6.13 |
| 공개일 | 6.15 |
| 유형 | 정보 유출 |
| 피해 | 일부 직원 내부 설문 내용 유출 |
| 원인 | 위탁 HR 설문 서비스(TinyPulse) 침해 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 닌텐도 오브 아메리카가 쓰던 직원 설문 SaaS TinyPulse(WebMD Health Services)가 뚫려 직원 설문 자료가 나갔습니다 [공식].
- 닌텐도는 자사 시스템과 고객·금융 정보는 영향이 없다고 밝혔습니다 [공식].
- 게임 서비스가 아니라 HR SaaS를 거친 위탁사 사고입니다. 게임사도 사내용 SaaS가 공격면이 됩니다 [추정].

## 2. 공격 기법

- 6월 15일 'ShadowByt3$'가 6월 13일 닌텐도 직원 데이터 859MB를 훔쳤다며 200만 달러를 요구했습니다. [주장] ([Nintendo Life, Hacker group claims to have stolen Nintendo data, posts $2 million ransom (2026.6)](https://www.nintendolife.com/news/2026/06/hacker-group-claims-to-have-stolen-nintendo-data-posts-usd2-million-ransom))
- 자료는 WebMD Health Services의 직원 몰입도·피드백 서비스 TinyPulse를 거쳐 나온 것으로 보도됐습니다. [보도] ([Nintendo Life, Hacker group claims to have stolen Nintendo data, posts $2 million ransom (2026.6)](https://www.nintendolife.com/news/2026/06/hacker-group-claims-to-have-stolen-nintendo-data-posts-usd2-million-ransom))
- 닌텐도 오브 아메리카는 내부 직원 설문에 쓰는 외부 서비스 TinyPulse 문제를 인지했고, 자사 시스템은 뚫리지 않았으며 고객·금융 정보 접근도 없다고 밝혔습니다. [공식] ([BleepingComputer, Nintendo confirms data stolen in WebMD subsidiary cyberattack (2026.6)](https://bleepingcomputer.com/news/security/nintendo-confirms-data-stolen-in-webmd-subsidiary-cyberattack))
- 유출 범위는 일부 직원의 내부 설문 내용이고 대부분 수년 전 자료라고 했습니다. [공식] ([BleepingComputer, Nintendo confirms data stolen in WebMD subsidiary cyberattack (2026.6)](https://bleepingcomputer.com/news/security/nintendo-confirms-data-stolen-in-webmd-subsidiary-cyberattack))
- 공격자는 은행 거래내역·W-9 양식·직원 ID도 있다고 주장했지만 확인되지 않았고, 이후 유출 링크를 올렸습니다. [주장] ([BleepingComputer, Nintendo confirms data stolen in WebMD subsidiary cyberattack (2026.6)](https://bleepingcomputer.com/news/security/nintendo-confirms-data-stolen-in-webmd-subsidiary-cyberattack))
- TinyPulse 쪽 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BleepingComputer, Nintendo Life, cm-alliance 2026년 6월 사고 정리.

## 3. 재발 방지 점검 포인트

- **HR SaaS:** 직원 설문·평가 SaaS에 넘기는 자료를 최소화하고 보존 기간을 계약에 넣습니다.
- **위탁사 통보:** 위탁사 유출 주장이 나오면 바로 연동 계정·API 키를 끊고 반출 범위를 확인합니다.

## 참고 자료

- BleepingComputer, Nintendo confirms data stolen in WebMD subsidiary cyberattack (2026.6.18): https://bleepingcomputer.com/news/security/nintendo-confirms-data-stolen-in-webmd-subsidiary-cyberattack
- Nintendo Life, Hacker group claims to have stolen Nintendo data, posts $2 million ransom (2026.6.16): https://www.nintendolife.com/news/2026/06/hacker-group-claims-to-have-stolen-nintendo-data-posts-usd2-million-ransom

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장 게임 표
