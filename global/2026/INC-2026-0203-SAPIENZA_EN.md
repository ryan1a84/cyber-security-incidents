# [Incident Record] Sapienza University of Rome (Italy)

> Summary: IT systems down for several days, academic disruption for about 120,000 students. Suspected ransomware (BabLock), path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0203-SAPIENZA |
| Target | Sapienza University of Rome (Italy) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.3 |
| Type | Ransomware |
| Damage | IT systems down for several days, academic disruption for about 120,000 students |
| Cause | Suspected ransomware (BabLock), path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Sapienza University of Rome, one of the largest universities in Europe, took its IT systems down after a cyberattack and spent several days recovering [Official]. Local media reported it as ransomware (BabLock) [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The university said it took systems down as a precaution after the cyberattack and was restoring from uninfected backups. [Official] ([TechCrunch, One of Europe's largest universities knocked offline for days after cyberattack (2026.2)](https://techcrunch.com/2026/02/05/one-of-europes-largest-universities-knocked-offline-for-days-after-cyberattack/))
- Email and work PCs were partly restricted, and the website was unreachable for more than three days. [Reported] ([TechCrunch, One of Europe's largest universities knocked offline for days after cyberattack (2026.2)](https://techcrunch.com/2026/02/05/one-of-europes-largest-universities-knocked-offline-for-days-after-cyberattack/))
- Corriere della Sera reported that a previously unseen group, 'Femwar02', used BabLock (Rorschach) ransomware, and a ransom demand arrived in which clicking a link starts a 72-hour countdown. [Reported] ([TechCrunch, One of Europe's largest universities knocked offline for days after cyberattack (2026.2)](https://techcrunch.com/2026/02/05/one-of-europes-largest-universities-knocked-offline-for-days-after-cyberattack/))
- Where we looked: TechCrunch (citing the university's social media notice and local reports), CM-Alliance February roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Places with many externally exposed services, like universities, should check VPN and remote access appliances and admin accounts first.
- **Recovery readiness:** Maintain offline and immutable backups, and set the recovery order for academic systems in advance.

## References

- TechCrunch, One of Europe's largest universities knocked offline for days after cyberattack (2026.2): https://techcrunch.com/2026/02/05/one-of-europes-largest-universities-knocked-offline-for-days-after-cyberattack/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches & Ransomware Attacks (2026.3): https://cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
