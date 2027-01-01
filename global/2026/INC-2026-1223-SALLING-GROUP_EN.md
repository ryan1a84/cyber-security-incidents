# [Incident Record] Salling Group (føtex, Bilka, Netto; retail, Denmark)

> Summary: Up to 175,000 current and former staff: ID numbers, addresses, phones. Break-in to its IT infrastructure, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-SALLING-GROUP |
| Target | Salling Group (føtex, Bilka, Netto; retail, Denmark) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | Up to 175,000 current and former staff: ID numbers, addresses, phones |
| Cause | Break-in to its IT infrastructure, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The IT infrastructure of Salling Group, a leading Danish retailer, was breached and data of up to 175,000 current and former staff in Denmark, Germany and Poland leaked. [Reported]
- Personal ID numbers, addresses and phone numbers are involved. The intrusion was found the week before and shut off at once; stores operate normally. [Reported]
- Separately, partner Sprinting Software leaked data of up to 7,000 customers who ordered meals from føtex and Bilka. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Nyheder.dk, Hackerangreb mod Salling Group rammer 175.000 medarbejdere (2026.12)](https://www.nyheder.dk/krim/175000-ramt-i-salling-group-laek/2566717))
- Where we looked: Nyheder.dk.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with alerts on bulk queries and downloads from customer databases and reissue of external accounts and sessions.
- **Purge ex-staff data:** Keep only what the law requires on former employees and delete ID numbers otherwise.
- **ID data retention:** Delete ID numbers and copies once checked; if they must stay, encrypt them apart from other customer data.

## References

- Nyheder.dk, Hackerangreb mod Salling Group rammer 175.000 medarbejdere (2026.12.23): https://www.nyheder.dk/krim/175000-ramt-i-salling-group-laek/2566717

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
