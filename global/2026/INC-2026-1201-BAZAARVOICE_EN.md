# [Incident Record] Retailers affected via Bazaarvoice (HEMA, dm, Noel Leeming, etc.) (Netherlands, Germany, etc.)

> Summary: About 500,000 HEMA customers and others (names, places of residence, emails). Breach of a SaaS vendor sending review request emails.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1201-BAZAARVOICE |
| Target | Retailers affected via Bazaarvoice (HEMA, dm, Noel Leeming, etc.) (Netherlands, Germany, etc.) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.1 |
| Type | Supply chain |
| Damage | About 500,000 HEMA customers and others (names, places of residence, emails) |
| Cause | Breach of a SaaS vendor sending review request emails |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Dutch retailer HEMA announced that data of about 500,000 customers was leaked through the hacking of Bazaarvoice, a US company that sends post-purchase review request emails [Official].
- Germany's dm and New Zealand's Noel Leeming also confirmed they were affected [Reported].

## 2. Attack Techniques

- The leaked HEMA data is names, places of residence and emails of customers who ordered online from September 10 to October 22. No passwords or payment data. [Official] ([NL Times, Hack at HEMA supplier exposes personal data of 500,000 customers (2026.12)](https://nltimes.nl/2026/12/01/hack-hema-supplier-exposes-personal-data-500000-customers))
- Bazaarvoice took its system offline and did not disclose when or how the hack occurred. [Reported] ([NL Times, Hack at HEMA supplier exposes personal data of 500,000 customers (2026.12)](https://nltimes.nl/2026/12/01/hack-hema-supplier-exposes-personal-data-500000-customers))
- The intrusion method and vulnerability type are undisclosed. Where we looked: NL Times, security media search. [Reported] ([NL Times, Hack at HEMA supplier exposes personal data of 500,000 customers (2026.12)](https://nltimes.nl/2026/12/01/hack-hema-supplier-exposes-personal-data-500000-customers))

## 3. Prevention Checkpoints

- **Review SaaS:** Reduce the order data passed to the review request email vendor to the fields needed to send the email.
- **Phishing preparedness:** Warn affected customers about emails impersonating the company, and check sender domain authentication (DMARC).

## References

- NL Times, Hack at HEMA supplier exposes personal data of 500,000 customers (2026.12.1): https://nltimes.nl/2026/12/01/hack-hema-supplier-exposes-personal-data-500000-customers

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
