# [Incident Record] Sri Lanka Ministry of Finance (Sri Lanka)

> Summary: USD 2.5 million payment due to Australia stolen. Ministry of Finance system hacked; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0423-SRI-LANKA-MOF |
| Target | Sri Lanka Ministry of Finance (Sri Lanka) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.23 |
| Type | Theft of funds |
| Damage | USD 2.5 million payment to Australia intercepted |
| Cause | External Resources Department system hacked; method undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Sri Lanka's Ministry of Finance said it lost a USD 2.5 million foreign currency payment that was to be sent to Australia in January 2026 due to a hack of the External Resources Department system [Official]. It is the largest amount ever lost to hacking by a state agency [Reported].

## 2. Attack Techniques

- The ministry said the External Resources Department (ERD) computer system was breached and it lost USD 2.5 million from a foreign currency payment in January 2026. [Official] ([Daily FT, Treasury officially responds: Claims hackers behind theft of funds (2026.4.23)](https://www.ft.lk/front-page/Treasury-officially-responds-Claims-hackers-behind-theft-of-funds/44-791018))
- The deputy minister of finance explained that they first noticed an attempted intrusion into the email server, and during the investigation found that a repayment due to Australia had disappeared. [Official] ([Dawn (AFP), Hackers steal $2.5m from Sri Lankan finance ministry (2026.4.24)](https://www.dawn.com/news/1994544))
- Four officials of the Public Debt Management Office were suspended. [Reported] ([Dawn (AFP), Hackers steal $2.5m from Sri Lankan finance ministry (2026.4.24)](https://www.dawn.com/news/1994544))
- It reported to SLCERT, the police cybercrime division, the CID and the central bank's Financial Intelligence Unit (FIU). [Official] ([Daily FT, Treasury officially responds: Claims hackers behind theft of funds (2026.4.23)](https://www.ft.lk/front-page/Treasury-officially-responds-Claims-hackers-behind-theft-of-funds/44-791018))
- The intrusion method and vulnerability type are undisclosed
- Where we looked: Daily FT, Dawn (AFP) reports. How the money was diverted (e.g., change of beneficiary account) was also not disclosed

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing email accounts through which overseas payment instructions pass and access permissions to the payment system.
- **Payment verification:** For overseas payments where the beneficiary account changed, reconfirm with the counterpart agency through a separate channel (phone, official letter).

## References

- Daily FT, Treasury officially responds: Claims hackers behind theft of funds (2026.4.23): https://www.ft.lk/front-page/Treasury-officially-responds-Claims-hackers-behind-theft-of-funds/44-791018
- Dawn (AFP), Hackers steal $2.5m from Sri Lankan finance ministry (2026.4.24): https://www.dawn.com/news/1994544

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
