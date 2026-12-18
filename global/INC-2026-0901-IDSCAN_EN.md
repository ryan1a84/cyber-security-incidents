# [Incident Record] IDScan.net (US)

> Summary: Driver's license records of more than 150 million people in the US and Canada were posted on a dark web search site. The company confirmed they were stolen from the cloud; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0901-IDSCAN |
| Target | IDScan.net (US) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 9.1 |
| Type | Data leak |
| Damage | Driver's license and ID information of 150 million+ people in the US and Canada leaked (reported) |
| Cause | Cloud system breach, intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- IDScan.net is an identity verification service used by venues, bars, cannabis dispensaries and others to check customers' IDs. On September 1, it was reported that driver's license records of more than 150 million people in the US and Canada could be searched by anyone on the dark web, and on September 10 the company confirmed that driver's license information had been stolen from its cloud system [Official]. The US Department of Defense is also aware, and the FBI is investigating [Reported].

## 2. Attack Techniques

- The company was informed of the hacking claim around September 1, and the same day Brian Krebs reported a dark web site where driver's license records of more than 150 million people could be searched. [Reported] ([TechCrunch, ID verification giant IDScan confirms data breach with more than 150 million driver's licenses stolen (2026.9)](https://techcrunch.com/2026/09/10/id-verification-giant-idscan-confirms-data-breach-with-more-than-150-million-drivers-licenses-stolen/))
- The company confirmed that hackers took driver's license information from its cloud system and said it was notifying those affected. [Official] ([TechCrunch, ID verification giant IDScan confirms data breach with more than 150 million driver's licenses stolen (2026.9)](https://techcrunch.com/2026/09/10/id-verification-giant-idscan-confirms-data-breach-with-more-than-150-million-drivers-licenses-stolen/))
- The leaked items are names, driver's license numbers and other government-issued ID numbers such as passports, and photos could reportedly also be viewed on the search site. [Reported] ([TechCrunch, ID verification giant IDScan confirms data breach with more than 150 million driver's licenses stolen (2026.9)](https://techcrunch.com/2026/09/10/id-verification-giant-idscan-confirms-data-breach-with-more-than-150-million-drivers-licenses-stolen/))
- There are reports that the breach lasted nearly a year, but the company did not say how the cloud was entered. [Reported] ([TechCrunch, ID verification giant IDScan confirms data breach with more than 150 million driver's licenses stolen (2026.9)](https://techcrunch.com/2026/09/10/id-verification-giant-idscan-confirms-data-breach-with-more-than-150-million-drivers-licenses-stolen/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: TechCrunch, Privacy Guides weekly roundup (9.4–10).

## 3. Prevention Checkpoints

- **Cause undisclosed:** After verification, keep only the needed items from original ID scans and set a short retention period.
- **Cloud storage:** Detect bulk lookups and exports from ID image storage and rotate access keys regularly.

## References

- TechCrunch, ID verification giant IDScan confirms data breach with more than 150 million driver's licenses stolen (2026.9.10): https://techcrunch.com/2026/09/10/id-verification-giant-idscan-confirms-data-breach-with-more-than-150-million-drivers-licenses-stolen/
- Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9.11): https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
