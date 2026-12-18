# [Incident Record] Bluspark Global (US)

> Summary: Customer data exposed through unauthenticated APIs and plaintext passwords on a cargo platform. No response to the report for weeks.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0114-BLUSPARK |
| Target | Bluspark Global (US) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.14 |
| Type | Information exposure |
| Damage | Shipment records since 2007 and account data potentially exposed |
| Cause | Unauthenticated API, plaintext passwords, admin-creation API |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Bluvoyix, the cargo platform of US logistics tech company Bluspark Global, exposed shipment records and account data externally through APIs without authentication [Reported]. It did not respond to a researcher's report for weeks and fixed it after a media inquiry. It said there were no signs of abuse.

## 2. Attack Techniques

- The API documentation said authentication was required, but in reality it returned sensitive data without a password. [Reported] ([TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1)](https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/))
- Employee and customer passwords (including admin accounts) were stored in plaintext and could be retrieved as is. [Reported] ([TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1)](https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/))
- Anyone could create an admin account with a documented API command, and the researcher used such an account to confirm access to customer data since 2007. [Reported] ([TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1)](https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/))
- There was no session token validation, and by altering the customer inquiry form's API call one could send phishing emails in the name of real customers. [Reported] ([TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1)](https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/))
- After the October 2025 report there was no response for weeks; the company later fixed most issues and said there were no signs of customer harm. [Reported] ([TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1)](https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/))

## 3. Prevention Checkpoints

- **Enforce API authentication:** Confirm before release, with unauthenticated call tests, that actual behavior matches the documentation.
- **Password storage:** Eliminate plaintext storage and switch to hashes such as bcrypt or Argon2.
- **Reporting channel:** Open a vulnerability disclosure program (VDP) and set response deadlines after receipt.

## References

- TechCrunch, US cargo tech company publicly exposed its shipping systems and customer data to the web (2026.1): https://techcrunch.com/2026/01/14/us-cargo-tech-company-publicly-exposed-its-shipping-systems-and-customer-data-to-the-web/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
