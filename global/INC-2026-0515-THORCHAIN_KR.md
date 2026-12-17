# [사고 기록] 토르체인 (탈중앙 크로스체인 거래 프로토콜, 스위스)

> 한 줄 요약: 볼트 1곳 탈취로 약 1,070만 달러 유출, 거래 중단. 원인 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0515-THORCHAIN |
| 대상 | 토르체인 (탈중앙 크로스체인 거래 프로토콜, 스위스) |
| 구분 | 해외 |
| 발생일 | 5.15 |
| 공개일 | 5.15 |
| 유형 | 가상자산 탈취 |
| 피해 | 프로토콜 자산 약 1,070만 달러 탈취, 거래 중단 |
| 원인 | 6개 볼트 중 1곳 탈취, 원인 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 탈중앙 크로스체인 거래 프로토콜 토르체인이 5월 15일 볼트 1곳이 뚫려 거래를 멈췄다고 밝혔습니다 [공식]. 손실은 약 1,070만 달러로, 프로토콜 보유 자산에 한정됐다고 했습니다 [공식].

## 2. 공격 기법

- 토르체인은 볼트가 탈취돼 거래를 중단했고, 사용자 자금은 안전하며 프로토콜 보유 자금만 영향을 받았다고 밝혔습니다. [공식] ([The Record, More than $10 million stolen from crypto platform THORChain (2026.05)](https://therecord.media/more-than-10-million-stolen-crypto-platform-thorchain))
- 네트워크가 이상 동작을 자동 탐지해 서명 활동을 멈췄다고 했습니다. [공식] ([The Record, More than $10 million stolen from crypto platform THORChain (2026.05)](https://therecord.media/more-than-10-million-stolen-crypto-platform-thorchain))
- 초기 분석가들은 비트코인 36개 이상(약 300만 달러)과 다른 코인 약 700만 달러가 빠져나간 것으로 봤습니다. [보도] ([The Record, More than $10 million stolen from crypto platform THORChain (2026.05)](https://therecord.media/more-than-10-million-stolen-crypto-platform-thorchain))
- 6개 볼트 가운데 1곳이 뚫렸고, 여러 블록체인에 걸친 프로토콜 자산이 피해를 봤습니다. [보도] ([Check Point Research, Threat Intelligence News (May 18, 2026) (2026.05)](https://research.checkpoint.com/wp-content/uploads/2026/05/Threat_Intelligence_News_2026-05-18.pdf))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: The Record, Check Point Research 주간 위협 정보(5.18).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 볼트 서명 키와 서명 노드 운영 권한부터 점검합니다.
- **자동 정지:** 이상 출금을 잡으면 서명을 자동으로 멈추는 장치가 피해를 줄였습니다. 출금 한도와 정지 조건을 미리 정해 둡니다.

## 참고 자료

- The Record, More than $10 million stolen from crypto platform THORChain (2026.05.15): https://therecord.media/more-than-10-million-stolen-crypto-platform-thorchain
- Check Point Research, Threat Intelligence News (May 18, 2026) (2026.05.18): https://research.checkpoint.com/wp-content/uploads/2026/05/Threat_Intelligence_News_2026-05-18.pdf

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
