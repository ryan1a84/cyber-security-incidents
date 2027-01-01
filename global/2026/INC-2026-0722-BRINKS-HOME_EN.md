# [Incident Record] Brinks Home (USA)

> Summary: Partial breach of a US home security company's internal systems. Attacker threatens to publish data; path and scale undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0722-BRINKS-HOME |
| Target | Brinks Home (USA) |
| Category | Overseas |
| Occurred | 7.20 |
| Disclosed | 7.22 |
| Type | Data leak |
| Damage | Partial breach of internal systems, threat to publish data |
| Cause | Unauthorized access to internal systems; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Dallas-based home security company Brinks Home disclosed on Wednesday, July 22 that there had been unauthorized access to part of its internal systems on July 20 [Official].
- It stated that core security services such as alarm monitoring were not affected. Leaked items and affected people are under investigation.

## 2. Attack Techniques

- The company first detected the unauthorized access on July 20, activated its response procedures and brought in external experts. [Official] ([teiss, Brinks Home discloses cyberattack, says attacker threatens to release stolen data (2026.07)](https://www.teiss.co.uk/news/brinks-home-discloses-cyberattack-says-attacker-threatens-to-release-stolen-data-17888))
- The intruder said it would publish the accessed information, and the company also warned that the data might be published. [Official] ([teiss, Brinks Home discloses cyberattack, says attacker threatens to release stolen data (2026.07)](https://www.teiss.co.uk/news/brinks-home-discloses-cyberattack-says-attacker-threatens-to-release-stolen-data-17888))
- One roundup says ShinyHunters claimed to have taken 4.9 million Salesforce records, but the company has not confirmed this. [Claimed] ([BlackFog, The State of Ransomware July 2026 (2026.08)](https://www.blackfog.com/the-state-of-ransomware-july-2026/))
- Where we looked: teiss, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the accounts and integrated app permissions connected to SaaS such as customer relationship management (CRM).
- **Bulk queries:** Turn on alerts that detect bulk queries and exports of SaaS customer records.

## References

- teiss, Brinks Home discloses cyberattack, says attacker threatens to release stolen data (2026.7.24): https://www.teiss.co.uk/news/brinks-home-discloses-cyberattack-says-attacker-threatens-to-release-stolen-data-17888
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
