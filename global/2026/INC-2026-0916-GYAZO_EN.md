# [Incident Record] Gyazo (Japan)

> Summary: Screenshot sharing service's DB stolen via a server vulnerability, leaking information on 23.62 million people along with session IDs and X integration tokens.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0916-GYAZO |
| Target | Gyazo (Japan) |
| Category | Overseas |
| Occurred | 9.11 |
| Disclosed | 9.16 |
| Type | Data leak |
| Damage | 23.62 million user records and 490 million image metadata records leaked |
| Cause | DB access by exploiting a server vulnerability |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Gyazo is a screenshot and image sharing service widely used in gaming communities as well. On September 11 its DB was stolen via a server vulnerability; it detected and fixed the issue the next day, but the data had already been taken [Official]. It briefly suspended the service and blocked file access for the leaked image IDs [Official].

## 2. Attack Techniques

- The attacker accessed the DB via a server vulnerability on September 11, and the company caught the anomaly and fixed the vulnerability on the 12th. [Official] ([BleepingComputer, Gyazo server flaw exploited to steal 23.6 million user records (2026.9)](https://www.bleepingcomputer.com/news/security/gyazo-server-flaw-exploited-to-steal-236-million-user-records/))
- The approximately 23.62 million user records contained emails, password hashes, login session IDs, X integration tokens, Google SSO emails and more. [Official] ([BleepingComputer, Gyazo server flaw exploited to steal 23.6 million user records (2026.9)](https://www.bleepingcomputer.com/news/security/gyazo-server-flaw-exploited-to-steal-236-million-user-records/))
- The approximately 490 million image metadata records (mostly from before January 2019) contained upload IPs, EXIF locations, OCR-extracted text and password hashes for private images; since the originals could be reached with the image ID alone, access to those files was blocked. [Official] ([BleepingComputer, Gyazo server flaw exploited to steal 23.6 million user records (2026.9)](https://www.bleepingcomputer.com/news/security/gyazo-server-flaw-exploited-to-steal-236-million-user-records/))
- The official announcement does not name the vulnerability type; one roundup says it was a command execution flaw in the image upload server. [Reported] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026))

## 3. Prevention Checkpoints

- **Upload server:** Isolate image processing and upload servers and keep DB account privileges minimal.
- **Session and integration tokens:** Hash or separately store session IDs and external integration tokens so they can be revoked in bulk during an incident.
- **Access to originals by ID alone:** Use signed URLs so that leaked image IDs alone cannot be used to view originals.

## References

- BleepingComputer, Gyazo server flaw exploited to steal 23.6 million user records (2026.9.18): https://www.bleepingcomputer.com/news/security/gyazo-server-flaw-exploited-to-steal-236-million-user-records/
- Privacy Guides, Data Breach Roundup (Sep 18 - 24, 2026) (2026.9.25): https://www.privacyguides.org/news/2026/09/25/data-breach-roundup-sep-18-24-2026/
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
