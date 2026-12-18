# [Incident Record] Hargreaves Lansdown (UK)

> Summary: Customer names, dates of birth, NI numbers and balances leaked; 2.2 million customers notified. Unauthorized access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1209-HARGREAVES-LANSDOWN |
| Target | Hargreaves Lansdown (UK) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.9 |
| Type | Data leak |
| Damage | Customer names, dates of birth, NI numbers and balances leaked; 2.2 million customers notified |
| Cause | Unauthorized access; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- UK investment platform Hargreaves Lansdown notified 2.2 million customers that a third party obtained some customer data [Official].
- It did not disclose the actual number of victims [Reported]. It said client money and investments are safe [Official].

## 2. Attack Techniques

- Leaked items are names, dates of birth, National Insurance (NI) numbers, contact details and account balances. [Official] ([Yahoo Finance UK, Hargreaves Lansdown cyber attack sees 'some client data obtained' (2026.12)](https://uk.finance.yahoo.com/news/hargreaves-lansdown-cyber-attack-sees-160500883.html))
- It said bank accounts, ID document copies, and passwords and security numbers were not taken. [Official] ([Yahoo Finance UK, Hargreaves Lansdown cyber attack sees 'some client data obtained' (2026.12)](https://uk.finance.yahoo.com/news/hargreaves-lansdown-cyber-attack-sees-160500883.html))
- The intrusion method and vulnerability type are undisclosed. Where we looked: Yahoo Finance UK, SC Media, security media search. [Reported] ([SC Media, Hargreaves Lansdown discloses data breach affecting customer information (2026.12)](https://www.scworld.com/brief/hargreaves-lansdown-discloses-data-breach-affecting-customer-information))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking internal systems and account permissions that can query NI numbers and balances together.
- **Secondary harm:** Strengthen customer guidance and withdrawal verification procedures in preparation for impersonation contacts using the leaked information.

## References

- Yahoo Finance UK, Hargreaves Lansdown cyber attack sees 'some client data obtained' (2026.12.9): https://uk.finance.yahoo.com/news/hargreaves-lansdown-cyber-attack-sees-160500883.html
- SC Media, Hargreaves Lansdown discloses data breach affecting customer information (2026.12.10): https://www.scworld.com/brief/hargreaves-lansdown-discloses-data-breach-affecting-customer-information

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
