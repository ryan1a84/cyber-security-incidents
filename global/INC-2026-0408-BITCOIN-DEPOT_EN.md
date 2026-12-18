# [Incident Record] Bitcoin Depot (US)

> Summary: About USD 3.66 million worth of bitcoin stolen from the company wallet. Settlement account credentials stolen.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0408-BITCOIN-DEPOT |
| Target | Bitcoin Depot (US) |
| Category | Overseas |
| Occurred | 3.23 |
| Disclosed | 4.8 |
| Type | Financial theft |
| Damage | 50.9 BTC (about USD 3.66 million) stolen from the company wallet |
| Cause | Settlement account credentials stolen after intrusion into internal systems |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Bitcoin ATM operator Bitcoin Depot reported the theft from its company wallet in an SEC 8-K [Official]. The attacker got into internal systems and obtained digital asset settlement account credentials, but how they initially got in was not disclosed.

## 2. Attack Techniques

- Unauthorized access was discovered on March 23; the attacker got into internal IT systems and took control of the credentials of the digital asset settlement account. [Official] ([SEC, Bitcoin Depot Inc. Form 8-K (Item 1.05) (2026.4.8)](https://www.sec.gov/Archives/edgar/data/1901799/000119312526147772/btm-20260406.htm))
- Using these credentials, about 50.903 BTC (about USD 3.665 million) was moved from the company wallet. [Official] ([SEC, Bitcoin Depot Inc. Form 8-K (Item 1.05) (2026.4.8)](https://www.sec.gov/Archives/edgar/data/1901799/000119312526147772/btm-20260406.htm))
- It said it found no evidence of access to or exfiltration of customer personal data and that the damage was limited to the company's business environment. [Official] ([SEC, Bitcoin Depot Inc. Form 8-K (Item 1.05) (2026.4.8)](https://www.sec.gov/Archives/edgar/data/1901799/000119312526147772/btm-20260406.htm))
- The intrusion method and vulnerability type are undisclosed
- Where we looked: SEC 8-K text

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking that settlement and withdrawal account credentials are not left in plaintext on internal systems.
- **Wallet controls:** Require multi-signature and separate approval for company wallet withdrawals, with real-time alerts on large transfers.

## References

- SEC, Bitcoin Depot Inc. Form 8-K (Item 1.05) (2026.4.8): https://www.sec.gov/Archives/edgar/data/1901799/000119312526147772/btm-20260406.htm

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
