# [Incident Record] Coinbase (crypto exchange, USA)

> Summary: Corporate funds stolen (outside estimates above $80M; amount not given by the company). Deposit processing bug exploited, details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-COINBASE |
| Target | Coinbase (crypto exchange, USA) |
| Category | Overseas |
| Occurred | 12.25 |
| Disclosed | 12.25 |
| Type | Crypto asset theft |
| Damage | Corporate funds stolen (outside estimates above $80M; amount not given by the company) |
| Cause | Deposit processing bug exploited, details undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 25 a deposit processing bug was exploited to take Coinbase corporate cash. The company called it a small amount and gave no figure. [Reported]
- On-chain analysts estimated withdrawals of about $80 million to $86 million. The company has not confirmed that those withdrawals are linked to the bug. [Reported]
- The company said customer funds and accounts were unaffected and the bug is patched. It is working to recover the money. [Reported]

## 2. Attack Techniques

- According to the company, the attacker abused a bug in deposit processing logic and did not access its systems or accounts. [Reported] ([The Hacker News, Hackers Exploit Coinbase Deposit Processing Bug (2026.12)](https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html))
- Analysts reported that most of the withdrawn USDC was swapped into ether and DAI. [Reported] ([The Hacker News, Hackers Exploit Coinbase Deposit Processing Bug (2026.12)](https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html))
- The details of the bug are undisclosed. [Reported] ([The Hacker News, Hackers Exploit Coinbase Deposit Processing Bug (2026.12)](https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html))
- Where we looked: The Hacker News and coverage quoting the Coinbase statement.

## 3. Prevention Checkpoints

- **Deposit finality checks:** Reconcile on-chain finality against the internal ledger through two independent paths before crediting a deposit.
- **Withdrawal anomaly holds:** Automatically hold large short-burst withdrawals across related wallets for human review.
- **Corporate fund limits:** Keep corporate balances in hot wallets and hourly withdrawal limits low.

## References

- The Hacker News, Hackers Exploit Coinbase Deposit Processing Bug (2026.12.25): https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
