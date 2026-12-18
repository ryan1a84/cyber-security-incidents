# [Incident Record] Anodot-integrated client companies (multiple countries)

> Summary: Snowflake and BigQuery data of multiple companies leaked via one analytics SaaS. Token theft.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0407-ANODOT-SAAS |
| Target | Anodot-integrated client companies (multiple countries) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.7 |
| Type | Supply chain |
| Damage | Chained leaks of Snowflake and BigQuery customer data |
| Cause | Client authentication tokens stolen via breach of analytics SaaS (Anodot) |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Anodot, a cloud analytics and anomaly detection SaaS, was breached, and tokens for data warehouses such as Snowflake that clients had integrated were handed over [Reported]. Rockstar Games and Vimeo confirmed damage [Official], and the attack group extorted downstream victim companies one by one [Reported].

## 2. Attack Techniques

- On April 7 it was reported that data of many Snowflake customers whose authentication tokens were taken in a SaaS integration vendor breach had been stolen. [Reported] ([CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in April 2026 (2026.5)](https://cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-april-2026))
- The attackers used authentication tokens stolen from Anodot to access client environments (mainly Snowflake) and extract data from multiple organizations. [Reported] ([BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28)](https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/))
- Earlier that month, Anodot had an outage in which its S3, Kinesis and Snowflake integrations could not pull data. [Reported] ([Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13)](https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again))
- Access using the tokens looked like a legitimate internal user to both Snowflake and the victim companies. [Reported] ([Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13)](https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again))
- Vimeo confirmed that some customer emails, technical data, video titles and metadata were viewed, and cut off all Anodot credentials and integrations. [Official] ([BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28)](https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/))
- ShinyHunters claimed to have Vimeo's Snowflake and BigQuery data and extorted it with an April 30 deadline. [Claimed] ([BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28)](https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/))

## 3. Prevention Checkpoints

- **SaaS integration tokens:** Keep an inventory of cloud DB tokens given to external analytics and monitoring tools and minimize their privileges and lifetimes.
- **Monitoring integration accounts:** Alert on bulk queries and new-IP access by integration accounts.
- **Vendor/partner breach response:** Have a procedure ready so tokens can be revoked and integrations cut immediately when a vendor/partner breach notice comes out.

## References

- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in April 2026 (2026.5): https://cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-april-2026
- BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28): https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/
- Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13): https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
