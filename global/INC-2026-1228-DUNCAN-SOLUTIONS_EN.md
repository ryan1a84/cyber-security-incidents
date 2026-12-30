# [Incident Record] Duncan Solutions (parking fine payment vendor, used by Philadelphia and Milwaukee, US)

> Summary: Online and phone payments down for Philadelphia Parking Authority and Milwaukee; no sign of a leak. All clients cut off after suspicious activity on one client's portal.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-DUNCAN-SOLUTIONS |
| Target | Duncan Solutions (parking fine payment vendor, used by Philadelphia and Milwaukee, US) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.28 |
| Type | Supply chain |
| Damage | Online and phone payments down for Philadelphia Parking Authority and Milwaukee; no sign of a leak |
| Cause | All clients cut off after suspicious activity on one client's portal |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- The vendor found suspicious activity on another municipality's payment portal and turned off online and phone payments for all clients. [Reported]
- 12.28: The Philadelphia Parking Authority and Milwaukee announced the outage. Neither is adding late fees. [Reported]
- Philadelphia expects service back by 2027.1.4. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Billy Penn, PPA online and phone payments disabled (2026.12.29)](https://billypenn.com/2026/12/29/philadelphia-parking-authority-online-phone-payments-disabled-cybersecurity/))
- Where we looked: Billy Penn, FOX6, DysruptionHub.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check at contract time whether the payment vendor separates portals by client.
- **Fallback:** Have a rule that pauses late fees automatically when the vendor is down.

## References

- Billy Penn, PPA online and phone payments disabled (2026.12.29): https://billypenn.com/2026/12/29/philadelphia-parking-authority-online-phone-payments-disabled-cybersecurity/
- FOX6, Milwaukee parking payments unavailable (2026.12.28): https://www.fox6now.com/news/milwaukee-parking-payments-online-phone-temporarily-unavailable
- DysruptionHub, Philadelphia Parking Authority payment outage (2026.12.28): https://dysruptionhub.com/philadelphia-parking-authority-payment-outage/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
