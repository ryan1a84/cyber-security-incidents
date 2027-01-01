# [Incident Record] Jeolse Robot (절세로봇) (tax management service production server)

> Summary: Possible leak of resident registration numbers, Hometax passwords, etc.; number of members undisclosed. Production server software vulnerability exploited; backdoor remained for about 11 months.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-JEOLSE-ROBOT |
| Target | Jeolse Robot (tax management service production server) |
| Category | Domestic |
| Occurred | Around 2025.12 |
| Disclosed | 12.4 |
| Type | Server software vulnerability |
| Damage | Possible leak of resident registration numbers, Hometax passwords, etc.; number of members undisclosed |
| Cause | Production server software vulnerability exploited; backdoor remained for about 11 months |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Around 2025.12: An external attacker intruded by exploiting a software vulnerability in the production server. [Official]
- 11.8: Access remained possible for about 11 months until the malware was fully removed. [Reported]
- 12.1: Confirmed DB exposure and reported to PIPC (intrusion incident reported to KISA). [Reported]
- 12.4: Via a notice and individual email/text notifications, announced the possible leak of all members' names, mobile numbers, and emails, and, for members who registered additional info, resident registration numbers, mobile carrier account passwords, business cards, account numbers, and some Hometax passwords; replaced service credentials and encryption keys. [Official]

## 2. Attack Techniques

- An external attacker intruded around December 2025 by exploiting a software vulnerability in the production server; the specific software and vulnerability name were not disclosed. [Official] ([Dailysecu (데일리시큐), [Exclusive] Signs Jeolse Robot server was hacked for 11 months… resident registration numbers and Hometax passwords may have leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209969))
- The breached server held both DB connection info and encryption keys, DB access restrictions were inadequate, and with no access records for the period, whether data was exfiltrated could not be confirmed. [Reported] ([Dailysecu, [Exclusive] Signs Jeolse Robot server was hacked for 11 months… resident registration numbers and Hometax passwords may have leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209969))
- The company removed the malware/backdoor and blocked communication with the attack server. [Reported] ([Dailysecu, [Exclusive] Signs Jeolse Robot server was hacked for 11 months… resident registration numbers and Hometax passwords may have leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209969))

## 3. Prevention Checkpoints

- **Production server:** Regularly check the patch status of externally exposed server software, and move DB connection info and encryption keys from server files to a separate key management system.
- **Detection:** Turn on monitoring of DB access records and server outbound communication (C2) to catch long-dormant backdoors.
- **Reducing damage:** Do not store third-party service credentials such as Hometax and mobile carrier passwords, or switch to tokens, and advise users to change those passwords.

## References

- Dailysecu, [Exclusive] Signs Jeolse Robot server was hacked for 11 months… resident registration numbers and Hometax passwords may have leaked (2026.12.4): https://www.dailysecu.com/news/articleView.html?idxno=209969

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
