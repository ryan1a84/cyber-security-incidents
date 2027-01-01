# [Incident Record] US Defense Manpower Data Center (DMDC) (USA)

> Summary: SSNs of about 3 million people leaked through a file sharing server vulnerability at the agency that runs the Department of Defense personnel DB. Went unnoticed for 9 months.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0918-DOD-DMDC |
| Target | US Defense Manpower Data Center (DMDC) (USA) |
| Category | Overseas |
| Occurred | 2025.10 |
| Disclosed | 9.18 |
| Type | Data leak |
| Damage | SSNs and personnel information of 2.76 million living and 294,000 deceased people leaked |
| Cause | File sharing system vulnerability, undetected for 9 months |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- DMDC is the agency that manages personnel records of US Department of Defense service members, civilian employees, retirees and families. A breach of its file sharing system became known through a notice dated September 18 [Official], and a Defense Department official said 2.76 million living people and 294,000 deceased people were affected [Reported].

## 2. Attack Techniques

- The DMDC notice stated that unauthorized access occurred through a security vulnerability in the file sharing system, and that unencrypted personal data was on the server. [Official] ([SecurityWeek, Pentagon personnel agency data breach impacts 3 million people (2026.9)](https://www.securityweek.com/pentagon-personnel-agency-data-breach-impacts-3-million-people/))
- Unauthorized access continued for about 9 months from October 2025 until discovery on July 16, 2026, and the system was restored after patching. [Official] ([SecurityWeek, Pentagon personnel agency data breach impacts 3 million people (2026.9)](https://www.securityweek.com/pentagon-personnel-agency-data-breach-impacts-3-million-people/))
- Leaked items include SSNs, names, dates of birth, contact information, personal details and military specialties. [Official] ([SecurityWeek, Pentagon personnel agency data breach impacts 3 million people (2026.9)](https://www.securityweek.com/pentagon-personnel-agency-data-breach-impacts-3-million-people/))
- A Defense Department official said only that 'a small number of unauthorized users' gained access, and did not disclose the vulnerable product name or vulnerability type. [Reported] ([ABC News (ABC7 NY), Pentagon breach exposed sensitive data on nearly 3 million people (2026.9)](https://abc7ny.com/story/pentagon-news-breach-exposed-sensitive-data-3-million-people/19888280/))

## 3. Prevention Checkpoints

- **File sharing servers:** Put externally reachable file sharing products on the asset inventory and apply their security patches first.
- **Long-dwell detection:** Compare bulk file queries and outbound transfers against normal baselines to catch access hiding for months.
- **Stored data:** Store identifiers such as SSNs encrypted, and do not keep originals on file sharing servers.

## References

- SecurityWeek, Pentagon personnel agency data breach impacts 3 million people (2026.9.29): https://www.securityweek.com/pentagon-personnel-agency-data-breach-impacts-3-million-people/
- ABC News (ABC7 NY), Pentagon breach exposed sensitive data on nearly 3 million people (2026.9.29): https://abc7ny.com/story/pentagon-news-breach-exposed-sensitive-data-3-million-people/19888280/
- Kaseya, The week in breach news 09/30/26 (2026.9.30): https://www.kaseya.com/blog/the-week-in-breach-news-09-30-26/
- Privacy Guides, Data Breach Roundup (Sep 25 - Oct 1, 2026) (2026.10.2): https://www.privacyguides.org/news/2026/10/02/data-breach-roundup-sep-25-oct-1-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
