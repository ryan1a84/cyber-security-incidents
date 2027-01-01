# [사고 기록] 코인베이스 (가상자산 거래소, 미국)

> 한 줄 요약: 회사 자금 탈취(외부 추정 8천만 달러 이상, 회사는 금액 미공개). 입금 처리 버그 악용, 상세 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1225-COINBASE |
| 대상 | 코인베이스 (가상자산 거래소, 미국) |
| 구분 | 해외 |
| 발생일 | 12.25 |
| 공개일 | 12.25 |
| 유형 | 가상자산 탈취 |
| 피해 | 회사 자금 탈취(외부 추정 8천만 달러 이상, 회사는 금액 미공개) |
| 원인 | 입금 처리 버그 악용, 상세 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12.25 입금 처리 버그가 악용돼 코인베이스의 회사 자금이 빠져나갔습니다. 회사는 "소액"이라고만 밝히고 금액은 공개하지 않았습니다. [보도]
- 온체인 분석가들은 인출 규모를 약 8천만~8,600만 달러로 추정했습니다. 회사는 이 인출과 버그의 관련성을 확인하지 않았습니다. [보도]
- 회사는 고객 자금과 계정에는 영향이 없고 버그는 패치했다고 밝혔습니다. 자금 회수를 진행 중입니다. [보도]

## 2. 공격 기법

- 입금 처리 로직의 버그를 악용했고, 시스템이나 계정에 침입한 흔적은 없다는 것이 회사 설명입니다. [보도] ([The Hacker News, Hackers Exploit Coinbase Deposit Processing Bug (2026.12)](https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html))
- 분석가들은 빠져나간 USDC 대부분이 이더리움과 DAI로 교환됐다고 봤습니다. [보도] ([The Hacker News, Hackers Exploit Coinbase Deposit Processing Bug (2026.12)](https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html))
- 버그의 구체적인 내용은 미공개입니다. [보도] ([The Hacker News, Hackers Exploit Coinbase Deposit Processing Bug (2026.12)](https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html))
- 찾아본 곳: The Hacker News, 코인베이스 발표 인용 보도.

## 3. 재발 방지 점검 포인트

- **입금 확정 검증:** 입금 반영 전에 온체인 확정 내역과 내부 장부를 독립된 두 경로로 대조합니다.
- **출금 이상 탐지:** 같은 주체로 보이는 여러 지갑의 단시간 대량 출금은 자동으로 보류하고 사람이 확인합니다.
- **회사 자금 한도:** 운영 지갑의 회사 자금 보유량과 시간당 출금 한도를 낮게 유지합니다.

## 참고 자료

- The Hacker News, Hackers Exploit Coinbase Deposit Processing Bug (2026.12.25): https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
