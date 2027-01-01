# [Incident Record] Airlines via APEXX Global (Ryanair, Jet2, Virgin Atlantic) (UK, Ireland)

> Summary: About 500,000 Ryanair and about 75,000 Jet2 customers, etc. Breach of payment provider APEXX Global; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-APEXX-AIRLINES |
| Target | Airlines via APEXX Global (Ryanair, Jet2, Virgin Atlantic) (UK, Ireland) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.11 |
| Type | Supply chain |
| Damage | About 500,000 Ryanair and about 75,000 Jet2 customers, etc. |
| Cause | Breach of payment provider APEXX Global; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A breach of London payment company APEXX Global leaked customer data of Ryanair, Jet2 and Virgin Atlantic together [Reported].
- Ryanair said the incident occurred in APEXX's systems, not its own IT [Official].

## 2. Attack Techniques

- Names, contact details and booking numbers of about 500,000 Ryanair passengers were leaked; payment information was not. The company said it 'occurred within APEXX's systems'. [Official] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))
- Jet2 had about 75,000 people affected (citing the BBC), about 20 of whom also had payment information included. Virgin Atlantic used APEXX for less than 1% of transactions, about 100 people. [Reported] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))
- How APEXX was breached is undisclosed. Where we looked: SecurityWeek (citing Reuters and the BBC). [Reported] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))

## 3. Prevention Checkpoints

- **Payment providers:** Reduce the booking and contact fields passed to payment providers to what payment processing requires.
- **Vendor/partner incident notification:** Include in contracts a breach notification deadline and an obligation to provide the list of affected customers.

## References

- SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12.14): https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
