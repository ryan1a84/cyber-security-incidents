# [Incident Record] Manchester Airports Group MAG (Manchester, Stansted, East Midlands, UK)

> Summary: Emails, phone numbers and vehicle registration numbers of about 8.7 million customers leaked. Breach by an external attacker; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0827-MAG-AIRPORTS |
| Target | Manchester Airports Group MAG (Manchester, Stansted, East Midlands, UK) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 8.27 |
| Type | Data leak |
| Damage | Emails, phone numbers and vehicle registration numbers of about 8.7 million customers leaked |
| Cause | Breach by an external attacker; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The UK's Manchester Airports Group stated that information on about 8.7 million customers was accessed in a breach by an 'unauthorized third party' [Official]. The attacker demanded a ransom, but the company did not pay [Official].

## 2. Attack Techniques

- Affected data is parking, lounge and fast track booking and airport Wi-Fi sign-up information, mostly Wi-Fi sign-up emails, it said. [Official] ([ITV News, Millions of customers' data accessed after cyber attack on Manchester Airports Group (2026.08)](https://www.itv.com/news/granada/2026-08-27/customers-data-accessed-after-cyber-attack-on-manchester-airports-group))
- Leaked items are emails, phone numbers, vehicle registration numbers and postcodes; payment information was not included because it is not stored, and airport operations were not affected. [Official] ([ITV News, Millions of customers' data accessed after cyber attack on Manchester Airports Group (2026.08)](https://www.itv.com/news/granada/2026-08-27/customers-data-accessed-after-cyber-attack-on-manchester-airports-group))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: ITV News (quoting the MAG announcement).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the marketing/customer DB where Wi-Fi sign-up and booking data is collected, and outsourced vendors' access rights.
- **Data reduction:** Set a retention period for Wi-Fi sign-up information and delete old records.

## References

- ITV News, Millions of customers' data accessed after cyber attack on Manchester Airports Group (2026.08.27): https://www.itv.com/news/granada/2026-08-27/customers-data-accessed-after-cyber-attack-on-manchester-airports-group

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
