# [Incident Record] Best Egg (US)

> Summary: About 790,000 people (SSNs, bank accounts, card numbers, etc.). Unauthorized access to a financial platform; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-BEST-EGG |
| Target | Best Egg (US) |
| Category | Overseas |
| Occurred | 10.25~10.26 |
| Disclosed | 11.24 |
| Type | Data leak |
| Damage | About 790,000 people (SSNs, bank accounts, card numbers, etc.) |
| Cause | Unauthorized access to a financial platform; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Personal loan company Best Egg reported the leak to attorneys general in several states starting November 24. The total is about 791,852 people [Official].
- Leaked items include SSNs, loan repayment account numbers, card numbers, dates of birth and login information [Official].

## 2. Attack Techniques

- On October 25–26 an unauthorized party entered the platform and took records containing personal data; anomalies were detected on October 26. [Official] ([Claim Depot, Best Egg Data Breach Impacts 791K+ People (summary of state attorney general filings) (2026.11)](https://www.claimdepot.com/data-breach/best-egg-2026-11))
- The company said it separately detected a credential stuffing attack targeting some customer accounts. [Official] ([Claim Depot, Best Egg Data Breach Impacts 791K+ People (summary of state attorney general filings) (2026.11)](https://www.claimdepot.com/data-breach/best-egg-2026-11))
- The intrusion method and vulnerability type are undisclosed. Where we looked: summary of state attorney general filings (Claim Depot), security media search. [Inferred]

## 3. Prevention Checkpoints

- **Cause undisclosed:** Find accounts and APIs on the loan platform that can look up customer records in bulk, and reduce their permissions and lookup limits.
- **Credential stuffing:** Group and block login failure spikes and multi-account attempts from the same IP.

## References

- Claim Depot, Best Egg Data Breach Impacts 791K+ People (summary of state attorney general filings) (2026.11): https://www.claimdepot.com/data-breach/best-egg-2026-11

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
