# [Incident Record] Brandt Information Services (state hunting and fishing license platform Go Outdoors, USA)

> Summary: License customers in 8 states including Florida and Georgia; number and data types under investigation. Unauthorized access to the license platform vendor; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-BRANDT-GO-OUTDOORS |
| Target | Brandt Information Services (state hunting and fishing license platform Go Outdoors, USA) |
| Category | Overseas |
| Occurred | 12.24 |
| Disclosed | 12.28 |
| Type | Data leak |
| Damage | License customers in 8 states including Florida and Georgia; number and data types under investigation |
| Cause | Unauthorized access to the license platform vendor; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.24–12.25: The vendor found the intrusion and closed the entry point by 12.26. [Reported]
- 12.28: Florida's wildlife commission announced that some customer data was compromised. [Reported]
- Georgia, Idaho, North Carolina, Oklahoma, South Carolina, Tennessee and Virginia also reported an impact. [Reported]
- Whether Social Security numbers are included is unconfirmed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([DysruptionHub, Cyber intrusion at Brandt (2026.12.30)](https://dysruptionhub.com/brandt-go-outdoors-harvest-reporting/))
- Where we looked: DysruptionHub, All About Cookies, East Idaho News, CBS19, WFLX.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Separate data and keys by agency in shared licensing systems.
- **Data collected:** Delete or tokenize Social Security numbers after a license is issued.

## References

- DysruptionHub, Cyber intrusion at Brandt (2026.12.30): https://dysruptionhub.com/brandt-go-outdoors-harvest-reporting/
- WFLX, FWC reports security breach (2026.12.29): https://www.wflx.com/2026/12/29/fwc-reports-security-breach-involving-florida-fishing-hunting-license-platform/
- All About Cookies, Go Outdoors license data breach (2026.12.31): https://allaboutcookies.org/go-outdoors-hunting-fishing-license-data-breach
- CBS19, Multiple Virginia departments hit (2026.12.31): https://www.cbs19news.com/news/multiple-virginia-departments-hit-by-cyberattacks/article_b08dbec8-ce1d-49f8-a457-a2da6c376498.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
