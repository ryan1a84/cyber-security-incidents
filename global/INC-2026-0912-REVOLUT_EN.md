# [Incident Record] Revolut (UK)

> Summary: Handed over customer ID copies and more in response to fake information requests from a real government agency email domain. No system breach.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0912-REVOLUT |
| Target | Revolut (UK) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 9.12 |
| Type | Data leak |
| Damage | Some customers' ID copies and transaction history provided to a third party |
| Cause | Information requests disguised as emails from a government agency domain |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Revolut is a UK fintech with banking operations in about 30 countries. On September 12 it confirmed that it was deceived by information requests impersonating government agencies and handed some customer data to an unauthorized third party [Official]. It said systems and customer funds were not affected [Official].

## 2. Attack Techniques

- Revolut said it handed over customer data in response to fake information requests from a real government agency email domain, describing it as a 'sophisticated external impersonation scam'. [Official] ([TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9)](https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/))
- The data handed over includes dates of birth, addresses, emails, phone numbers, and copies of passports and driver's licenses, and may also have included verification selfies, statements and transaction history. [Official] ([TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9)](https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/))
- It did not disclose the agency's name, whether the mailbox was taken over, or the number of affected customers, saying only it was a 'limited' number. [Official] ([TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9)](https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/))
- A security researcher claimed it appeared to target high-net-worth individuals. [Claimed] ([TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9)](https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/))
- The government domain could likely be used because an agency mail account was taken over. [Inferred] ([TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9)](https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/))

## 3. Prevention Checkpoints

- **Law enforcement information requests:** Reply to requests received by email only after verifying separately via the agency's main number or dedicated portal. (based on inferred path)
- **Request anomaly detection:** Hold requests when requests focused on high-value customers from the same agency cluster in a short period.
- **Scope of disclosure:** Release only the minimum items matching the request's legal basis, and require separate approval for selfies and original ID documents.

## References

- TechCrunch, Revolut confirms customer data breach through fake government requests (2026.9.12): https://techcrunch.com/2026/09/12/revolut-confirms-customer-data-breach-through-fake-government-requests/
- Privacy Guides, Data Breach Roundup (Sep 11 - 17, 2026) (2026.9.18): https://www.privacyguides.org/news/2026/09/18/data-breach-roundup-sep-11-17-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
