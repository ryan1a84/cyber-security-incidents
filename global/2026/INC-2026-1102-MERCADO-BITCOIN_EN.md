# [Incident Record] Mercado Bitcoin (crypto asset exchange, Brazil)

> Summary: More than USD 46 million drained (blockchain firm estimate), deposits and withdrawals suspended. Intrusion path undisclosed; company claims no customer losses.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1102-MERCADO-BITCOIN |
| Target | Mercado Bitcoin (crypto asset exchange, Brazil) |
| Category | Overseas |
| Occurred | 11.1 (outflow began Sunday night) |
| Disclosed | 11.2 |
| Type | Crypto asset theft |
| Damage | More than USD 46 million drained (blockchain firm estimate), deposits and withdrawals suspended |
| Cause | Intrusion path undisclosed; company claims no customer losses |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Latin America's largest crypto asset platform, with about 4.5 million customers, confirmed a cyberattack and halted all deposits and withdrawals on the morning of November 2 [Official].
- Blockchain security firms estimated more than USD 46 million left the platform the previous night, and Tether and others froze about USD 6.5 million [Reported].

## 2. Attack Techniques

- The company said there were no customer losses or data leaks and published the addresses the stolen funds went to. [Official] ([The Record, Report on Mercado Bitcoin crypto asset theft and suspension of deposits and withdrawals (2026.11)](https://therecord.media/mercado-bitcoin-brazil-cryptocurrency-heist))
- Experts disputed the company's account, citing on-chain evidence that funds were also drained from some customer wallets. [Reported] ([The Record, Report on Mercado Bitcoin crypto asset theft and suspension of deposits and withdrawals (2026.11)](https://therecord.media/mercado-bitcoin-brazil-cryptocurrency-heist))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: The Record, Cyber Management Alliance November roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking hot wallet withdrawal signing privileges and the accounts that can access signing servers.
- **Bulk withdrawals:** Set limits that automatically halt consecutive withdrawals at unusual times or amounts.

## References

- The Record, Report on Mercado Bitcoin crypto asset theft and suspension of deposits and withdrawals (2026.11.2): https://therecord.media/mercado-bitcoin-brazil-cryptocurrency-heist

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
