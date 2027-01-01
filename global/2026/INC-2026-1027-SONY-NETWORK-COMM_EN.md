# [Incident Record] Sony Network Communications (So-net, plala, Japan)

> Summary: Data of over 2.5 million customers of a Sony-affiliated ISP stolen. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1027-SONY-NETWORK-COMM |
| Target | Sony Network Communications (So-net, plala, Japan) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.27 |
| Type | Data leak |
| Damage | Data of over 2.5 million customers stolen |
| Cause | Path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Sony-affiliated internet service provider Sony Network Communications said on October 27 that data of more than 2.5 million people had been stolen [Official].
- The incident occurred in early October; in the same period Japan saw a string of large leaks including JAL, Burger King Japan and Capcom, and the Prime Minister ordered emergency measures [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The leaked items and intrusion method did not appear in reports. [Reported] ([The Record, Japan Airlines warns of data breach as country grapples with multiple cyber incidents (2026.10.28)](https://therecord.media/japan-airlines-warns-of-breach-country-grapples-with-incidents))
- Where we looked: The Record's roundup of Japanese incidents (the company's original notice could not be opened).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking external services that reach the customer member DB and admin access paths.
- **Bulk exfiltration:** Set alerts that detect bulk queries and exports from the member DB.

## References

- The Record, Japan Airlines warns of data breach as country grapples with multiple cyber incidents (2026.10.28): https://therecord.media/japan-airlines-warns-of-breach-country-grapples-with-incidents

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
