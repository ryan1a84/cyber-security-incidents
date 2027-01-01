# [Incident Record] Greene County (Georgia, US)

> Summary: A cyberattack on a Georgia county took all servers offline. No evidence of data theft; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0715-GREENE-COUNTY-GA |
| Target | Greene County (Georgia, US) |
| Category | Overseas |
| Occurred | 7.9 |
| Disclosed | 7.15 |
| Type | Service outage |
| Damage | All county servers offline; no evidence of leak |
| Cause | Attack on county network; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Greene County, Georgia said it detected a cyberattack on Thursday, July 9, and its contracted IT company took all county servers down [Official].
- The sheriff's office and the 911 system were not affected. The disclosure date is based on the date of the report we opened (7.15).

## 2. Attack Techniques

- After detecting the attack, the contracted IT company took all servers offline to isolate the problem. [Official] ([FOX 5 Atlanta, Why Greene County took its entire computer network offline (2026.07)](https://www.fox5atlanta.com/news/why-greene-county-took-its-entire-computer-network-offline))
- It said there was no evidence that personal or county information was accessed or stolen. [Official] ([FOX 5 Atlanta, Why Greene County took its entire computer network offline (2026.07)](https://www.fox5atlanta.com/news/why-greene-county-took-its-entire-computer-network-offline))
- How the intrusion happened and what malware was involved have not yet been confirmed. One roundup says INC claimed the attack. [Reported] ([BlackFog, The State of Ransomware July 2026 (2026.08)](https://www.blackfog.com/the-state-of-ransomware-july-2026/))
- Where we looked: FOX 5 Atlanta, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review how the contracted IT company's remote management tools and accounts reach the county network.
- **Recovery:** Define a recovery order and offline backups that can restore public services when all servers are taken down.

## References

- FOX 5 Atlanta, Why Greene County took its entire computer network offline (2026.7.15): https://www.fox5atlanta.com/news/why-greene-county-took-its-entire-computer-network-offline
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
