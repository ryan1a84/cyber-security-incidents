# [Incident Record] ManoMano (France)

> Summary: Customer names, contact details and support histories leaked; 37.8 million records is a claim. Takeover of a customer service outsourced processor's agent account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0227-MANOMANO |
| Target | ManoMano (France) |
| Category | Overseas |
| Occurred | January |
| Disclosed | 2.27 |
| Type | Data leak |
| Damage | Customer names, contact details and support histories leaked; 37.8 million records is a claim |
| Cause | Takeover of a customer service outsourced processor's agent account |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- European DIY online store ManoMano notified customers that customer data was illegally extracted from an agent account at its customer service outsourced processor [Official]. The company did not disclose the scale; on a hacking forum there was a claim of 37.8 million accounts and 935,000 support tickets [Claimed].

## 2. Attack Techniques

- ManoMano stated that 'illegal data extraction took place from the account of one subcontractor agent', and that it blocked the account on the day it discovered the problem. [Official] ([The Register, French DIY etailer ManoMano admits customer data stolen (2026.2)](https://www.theregister.com/2026/02/27/manomano_breach/))
- It was notified in January that its customer service outsourced processor had been attacked. It said the leaked items are names, emails, phone numbers and support histories, and that passwords are not involved. [Official] ([The Register, French DIY etailer ManoMano admits customer data stolen (2026.2)](https://www.theregister.com/2026/02/27/manomano_breach/))
- Zendesk was mentioned as the path, but Zendesk denied a platform breach, calling it 'an account takeover that occurred outside our platform'. [Reported] ([The Register, French DIY etailer ManoMano admits customer data stolen (2026.2)](https://www.theregister.com/2026/02/27/manomano_breach/))
- A user named 'Indra' claimed to have 37.8 million accounts (about 43GB) of customers in France, Spain, Italy, Germany and the UK, plus 13,500 attachments. [Claimed] ([The Register, French DIY etailer ManoMano admits customer data stolen (2026.2)](https://www.theregister.com/2026/02/27/manomano_breach/))

## 3. Prevention Checkpoints

- **Outsourced processor accounts:** Make phishing-resistant MFA and access IP restrictions a contract condition for outsourced customer service agent accounts too.
- **Query scope:** Limit ticket and customer lookup counts and exports, with alerts, so a single agent cannot download all customers.
- **Damage reduction:** Set retention periods for personal data and attachments left in support records and delete them.

## References

- The Register, French DIY etailer ManoMano admits customer data stolen (2026.2): https://www.theregister.com/2026/02/27/manomano_breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
