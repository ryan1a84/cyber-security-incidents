# [Incident Record] SafePal (crypto asset hardware wallet, country unknown)

> Summary: Shipping data of about 40,000 hardware wallet buyers leaked via an order lookup plugin vulnerability; a sale post appeared.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0816-SAFEPAL |
| Target | SafePal (crypto asset hardware wallet, country unknown) |
| Category | Overseas |
| Occurred | 2025.3.2–2026.4.11 |
| Disclosed | 8.16 |
| Type | Data leak |
| Damage | Names, addresses, emails, phone numbers and order history of 39,798 customers |
| Cause | Vulnerability in the order lookup function of an order information plugin |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- SafePal announced the leak of order data of about 39,798 customers on the day a sale post appeared on a hacking forum [Official].
- It said seed phrases, private keys, wallet passwords, bank accounts, cards and ID numbers were not included [Official].

## 2. Attack Techniques

- Order data from 2025.3.2–2026.4.11 was exfiltrated through a vulnerability in the order lookup function of a customer order information plugin. [Official] ([SecurityWeek, SafePal breach impacts 40,000 (2026.8)](https://www.securityweek.com/40000-impacted-by-safepal-data-breach/))
- It received the first report in May but handled it as a single case, and only later learned that, due to a bug, order data had remained far longer than intended. [Official] ([SecurityWeek, SafePal breach impacts 40,000 (2026.8)](https://www.securityweek.com/40000-impacted-by-safepal-data-breach/))
- It said it took down 30+ impersonation sites and phishing links. [Official] ([SecurityWeek, SafePal breach impacts 40,000 (2026.8)](https://www.securityweek.com/40000-impacted-by-safepal-data-breach/))

## 3. Prevention Checkpoints

- **Order lookups:** Add login or additional authentication so the order lookup API does not respond to an order number alone. (based on inferred path)
- **Catch it earlier:** Don't close external reports as single cases; check for traces of exhaustive queries against the same function.
- **Reduce damage:** Set a retention deadline for addresses and contact details of delivered orders and delete them.

## References

- SecurityWeek, 40,000 Impacted by SafePal Data Breach (2026.8.17): https://www.securityweek.com/40000-impacted-by-safepal-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
