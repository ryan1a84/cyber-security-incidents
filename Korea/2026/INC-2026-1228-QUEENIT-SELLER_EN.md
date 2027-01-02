# [Incident Record] RapportLabs (라포랩스) (Queenit fashion platform, seller system)

> Summary: Sellers' representatives, business numbers, payout accounts, contacts; scale undisclosed. Seller system entered with an account and stolen tokens.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-QUEENIT-SELLER |
| Target | RapportLabs (라포랩스) (Queenit fashion platform, seller system) |
| Category | Domestic |
| Occurred | 12.27 |
| Disclosed | 12.28 |
| Type | Account takeover |
| Damage | Sellers' representatives, business numbers, payout accounts, contacts; scale undisclosed |
| Cause | Seller system entered with an account and stolen tokens |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.27: An outsider entered the seller management system. [Reported]
- 12.28: Sellers were told. The press reported it on 12.31. [Reported]
- Buyer data was not affected. The company promised to cover any financial loss. [Reported]

## 2. Attack Techniques

- The company disabled the account used and revoked the stolen tokens. How they were stolen is undisclosed. [Reported] ([Digital Times, Queenit seller data leaked (2026.12.31)](https://www.dt.co.kr/article/12103366))
- Where we looked: Digital Times, a tracking site.

## 3. Prevention Checkpoints

- **Admin tokens:** Shorten token lifetime and drop tokens used from a new IP or device.
- **Payout accounts:** Call back a registered number before changing a payout account.

## References

- Digital Times, Queenit seller data leaked (2026.12.31): https://www.dt.co.kr/article/12103366

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
