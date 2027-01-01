# [Incident Record] Convercus (loyalty platform, Germany)

> Summary: Loyalty members of toom, INTERSPORT, EURONICS, OBI and others. Unauthorized access to the loyalty platform, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1219-CONVERCUS |
| Target | Convercus (loyalty platform, Germany) |
| Category | Overseas |
| Occurred | 12.19 detected |
| Disclosed | 12.19 |
| Type | Supply chain |
| Damage | Loyalty members of toom, INTERSPORT, EURONICS, OBI and others |
| Cause | Unauthorized access to the loyalty platform, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Munich-based Convercus, which runs loyalty cards and coupons for retailers, detected unauthorized access on Dec 19 and shut the platform the same day. Data were reportedly copied. [Reported]
- toom lost names and card numbers; INTERSPORT names, addresses, emails, birth dates and phones. EURONICS app users may be affected, while OBI reports only a limited coupon function. [Reported]
- The total number of people is undisclosed. [Reported]

## 2. Attack Techniques

- One loyalty operator was breached, exposing members of several retailers at once. [Reported] ([t-online, Datenleck trifft Toom, Obi und Intersport (2026.12)](https://www.t-online.de/digital/aktuelles/id_101590788/cyber-angriff-datenleck-trifft-toom-obi-euronics-und-intersport.html))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([t-online, Datenleck trifft Toom, Obi und Intersport (2026.12)](https://www.t-online.de/digital/aktuelles/id_101590788/cyber-angriff-datenleck-trifft-toom-obi-euronics-und-intersport.html))
- Where we looked: t-online.

## 3. Prevention Checkpoints

- **Isolate tenants:** Split keys and storage per tenant so one breached customer or shared tool does not open the rest.
- **Minimize vendor data:** Send vendors only the customer fields the job needs, and get proof of deletion once it is done.
- **Cut integrations fast:** Define an owner and a procedure to revoke and reissue API keys and linked accounts as soon as a partner is breached.

## References

- t-online, Datenleck trifft Toom, Obi und Intersport (2026.12.24): https://www.t-online.de/digital/aktuelles/id_101590788/cyber-angriff-datenleck-trifft-toom-obi-euronics-und-intersport.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
