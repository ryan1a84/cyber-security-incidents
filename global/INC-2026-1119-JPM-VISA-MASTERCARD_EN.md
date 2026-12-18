# [Incident Record] JPMorgan, Visa, Mastercard (USA)

> Summary: About 16,000 JPM customer emails (reported) and more; card numbers not affected. Breach of an external vendor that held marketing data (posted by N0n).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1119-JPM-VISA-MASTERCARD |
| Target | JPMorgan, Visa, Mastercard (USA) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.19 |
| Type | Supply chain |
| Damage | About 16,000 JPM customer emails (reported) and more; card numbers not affected |
| Cause | Breach of an external vendor that held marketing data (posted by N0n) |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- When extortion group N0n posted the three companies' data on November 16, all three confirmed it was an external vendor incident [Official].
- The JPMorgan-related data seen by Reuters contained about 16,000 email addresses [Reported]. Visa and Mastercard said payment information such as card numbers was not affected [Official].

## 2. Attack Techniques

- JPMorgan stated that some vendors providing services to it were attacked and marketing data held by the vendors was accessed. [Official] ([SecurityWeek, JPMorgan, Visa, Mastercard Cite Third-Party Incidents Amid Data Leak (2026.11)](https://www.securityweek.com/jpmorgan-visa-mastercard-cite-third-party-incidents-amid-data-leak/))
- Visa described it as an incident at a third-party service provider in the Asia-Pacific region, and Mastercard as exposure of emails of some cardholders in one benefits program. [Official] ([SecurityWeek, JPMorgan, Visa, Mastercard Cite Third-Party Incidents Amid Data Leak (2026.11)](https://www.securityweek.com/jpmorgan-visa-mastercard-cite-third-party-incidents-amid-data-leak/))
- None of the three companies disclosed the vendor name or intrusion method. Where we looked: SecurityWeek, security media search. [Reported] ([SecurityWeek, JPMorgan, Visa, Mastercard Cite Third-Party Incidents Amid Data Leak (2026.11)](https://www.securityweek.com/jpmorgan-visa-mastercard-cite-third-party-incidents-amid-data-leak/))

## 3. Prevention Checkpoints

- **Marketing vendors:** Reduce customer data passed to vendors to the items needed for the campaign and put retention periods in the contract.
- **Vendor list:** Regularly review the list of marketing vendors holding customer data and their access accounts.

## References

- SecurityWeek, JPMorgan, Visa, Mastercard Cite Third-Party Incidents Amid Data Leak (2026.11.20): https://www.securityweek.com/jpmorgan-visa-mastercard-cite-third-party-incidents-amid-data-leak/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
