# [Incident Record] London Hydro (런던 하이드로) (Canada)

> Summary: Possible leak of electricity customers' contact, account and meter data. Scale and path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0622-LONDON-HYDRO |
| Target | London Hydro (Canada) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.22 |
| Type | Data leak |
| Damage | Possible leak of customer contact details, billing accounts and meter data |
| Cause | Unauthorized access; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The electric utility of London, Ontario, Canada, with over 160,000 customers, began sending notices that some customer personal data may have been exposed [Official].
- It did not disclose the number of affected customers, whether data was actually exfiltrated, or any impact on grid operation systems [Reported].

## 2. Attack Techniques

- Potentially exposed items are name, address, email, phone number, account and billing numbers, service address, rate plan and contract start date, and meter information. [Official] ([SC Media, London Hydro customer data potentially compromised in security incident (2026.6)](https://www.scworld.com/brief/london-hydro-customer-data-potentially-compromised-in-security-incident))
- It said bank and card data, dates of birth and government-issued ID numbers were not included. [Official] ([SC Media, London Hydro customer data potentially compromised in security incident (2026.6)](https://www.scworld.com/brief/london-hydro-customer-data-potentially-compromised-in-security-incident))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: SC Media (citing The Register report), cm-alliance June roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external paths and outsourced accounts that reach the customer information system (CIS) and billing system.
- **Secondary damage:** Data mixing account and meter numbers is directly usable for billing-impersonation phishing. Pin down the company's official contact channels in customer notices.

## References

- SC Media, London Hydro customer data potentially compromised in security incident (2026.6.22): https://www.scworld.com/brief/london-hydro-customer-data-potentially-compromised-in-security-incident

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
