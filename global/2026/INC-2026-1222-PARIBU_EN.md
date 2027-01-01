# [Incident Record] Paribu (crypto exchange, Türkiye)

> Summary: About $13.6M drained from hot wallets, covered by company. 39 unauthorized hot-wallet withdrawals, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-PARIBU |
| Target | Paribu (crypto exchange, Türkiye) |
| Category | Overseas |
| Occurred | 12.22 |
| Disclosed | 12.22 |
| Type | Crypto asset theft |
| Damage | About $13.6M drained from hot wallets, covered by company |
| Cause | 39 unauthorized hot-wallet withdrawals, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- About $13.6 million left the hot wallets of Turkish exchange Paribu in 39 transactions over 12 minutes from 10:24 p.m. local time on December 22. [Reported]
- The company said most assets are in cold storage, customer funds are safe and it will cover all losses. Deposits and withdrawals were paused and reopened in stages from December 23. [Reported]

## 2. Attack Techniques

- The company said its policy engine blocked further withdrawals once cumulative outflows hit a threshold. [Reported] ([Türkiye Today, Turkish crypto exchange Paribu reports hot wallet breach (2026.12)](https://www.turkiyetoday.com/business/turkish-crypto-exchange-paribu-reports-15m-hot-wallet-breach-3235092))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([Türkiye Today, Turkish crypto exchange Paribu reports hot wallet breach (2026.12)](https://www.turkiyetoday.com/business/turkish-crypto-exchange-paribu-reports-15m-hot-wallet-breach-3235092))
- Where we looked: Türkiye Today, SlowMist incident list.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the cause is known, regenerate hot-wallet signing keys and review access to the signing request system.
- **Tighten velocity limits:** Aggregate rapid withdrawals across chains and halt automatically at a lower total.

## References

- Türkiye Today, Turkish crypto exchange Paribu reports hot wallet breach (2026.12.23): https://www.turkiyetoday.com/business/turkish-crypto-exchange-paribu-reports-15m-hot-wallet-breach-3235092
- ForkLog, Crypto Exchange Paribu to Compensate Clients After Hack (2026.12.23): https://forklog.com/en/crypto-exchange-paribu-to-compensate-clients-after-hack

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
