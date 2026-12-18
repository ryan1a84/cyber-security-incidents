# [Incident Record] Eastman Kodak (USA)

> Summary: Unauthorized access to some company data confirmed. ShinyHunters claims 2.2 million customer records; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0618-EASTMAN-KODAK |
| Target | Eastman Kodak (USA) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.18 |
| Type | Data leak |
| Damage | Some company data accessed; 2.2 million records claimed |
| Cause | Unauthorized access; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- ShinyHunters claimed to have taken 2.2 million records of Kodak customer personal data and internal materials, and threatened Kodak to make contact by June 18 [Claimed].
- Kodak confirmed there was unauthorized access to a limited amount of company data and that the incident appears to have been contained [Official].
- It brought in external security experts and reported to law enforcement [Official].

## 2. Attack Techniques

- Kodak told BleepingComputer and SecurityWeek that "a limited amount of company data" was accessed but did not explain which items. [Official] ([Malwarebytes, Kodak confirms breach as ShinyHunters' leak threat reaches deadline (2026.6)](https://www.malwarebytes.com/blog/news/2026/06/kodak-confirms-breach-as-shinyhunters-leak-threat-reaches-deadline))
- ShinyHunters claimed "more than 2.2 million records of customer personal data and internal corporate data" but published no evidence. [Claimed] ([Malwarebytes, Kodak confirms breach as ShinyHunters' leak threat reaches deadline (2026.6)](https://www.malwarebytes.com/blog/news/2026/06/kodak-confirms-breach-as-shinyhunters-leak-threat-reaches-deadline))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Malwarebytes (citing BleepingComputer and SecurityWeek), cm-alliance June roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review help desk impersonation calls (vishing), which ShinyHunters often uses, and SaaS integrated app approval paths.
- **SaaS bulk lookups:** Alert on bulk API lookups of CRM and customer DBs and on token issuance to unfamiliar integrated apps.

## References

- Malwarebytes, Kodak confirms breach as ShinyHunters' leak threat reaches deadline (2026.6.18): https://www.malwarebytes.com/blog/news/2026/06/kodak-confirms-breach-as-shinyhunters-leak-threat-reaches-deadline

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
