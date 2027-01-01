# [Incident Record] City of Tilburg (local government, Netherlands)

> Summary: All in-person appointments cancelled for at least two days. Attack on city network, breach being investigated, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-TILBURG-CITY |
| Target | City of Tilburg (local government, Netherlands) |
| Category | Overseas |
| Occurred | 12.11 systems taken offline |
| Disclosed | 12.14 |
| Type | Service outage |
| Damage | All in-person appointments cancelled for at least two days |
| Cause | Attack on city network, breach being investigated, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Tilburg took part of its systems offline as a precaution on Friday (presumably Dec 11) after a cyberattack. [Reported]
- All in-person appointments on Dec 14 and 15 were cancelled and new ones could not be booked. Weddings and off-site services went ahead. [Reported]
- The city is investigating whether hackers entered the network and said there was no sign that residents’ data was stolen. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([DutchNews.nl, Appointments cancelled after hackers target Tilburg city council (2026.12)](https://www.dutchnews.nl/2026/12/appointments-cancelled-after-hackers-target-tilburg-city-council/))
- Where we looked: DutchNews.nl. A Binnenlands Bestuur article was seen only in search results.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, check patches and access logs on internet-facing remote access devices and admin pages.
- **Fallback channel:** Prepare a manual process so urgent ID and birth registrations can continue when booking is down.

## References

- DutchNews.nl, Appointments cancelled after hackers target Tilburg city council (2026.12.14): https://www.dutchnews.nl/2026/12/appointments-cancelled-after-hackers-target-tilburg-city-council/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
