# [Incident Record] Government of Alberta (Canada)

> Summary: Health and social insurance numbers of up to 350,000; about 500 GB. Dev and test systems holding real data breached, exact path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-ALBERTA-GOVERNMENT |
| Target | Government of Alberta (Canada) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.16 |
| Type | Data leak |
| Damage | Health and social insurance numbers of up to 350,000; about 500 GB |
| Cause | Dev and test systems holding real data breached, exact path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On the evening of December 16, Alberta said provincial systems were breached and some residents' personal information was accessed. The Canadian Centre for Cyber Security had alerted it on December 12. [Reported]
- On December 19 the province estimated up to 350,000 people could be affected. About 500 GB was taken, including names, birth dates, addresses, health care numbers and social insurance numbers. [Reported]
- A hacking group called Azur claimed 523 GB, saying 415 GB came from 26 Azure storage accounts. [Claimed]

## 2. Attack Techniques

- The breach hit government development and testing systems that mixed real and fictitious records. The province's own review flagged how login credentials are managed in those environments. [Reported] ([PPC Land, Alberta's 500GB breach came from a test system holding real people's data (2026.12)](https://ppc.land/albertas-500gb-breach-came-from-a-test-system-holding-real-peoples-data/))
- How attackers obtained credentials has not been disclosed. [Reported] ([PPC Land, Alberta's 500GB breach came from a test system holding real people's data (2026.12)](https://ppc.land/albertas-500gb-breach-came-from-a-test-system-holding-real-peoples-data/))
- Where we looked: The Record, MobileSyrup(Daily Hive), PPC Land.

## 3. Prevention Checkpoints

- **No real data in test:** Allow only synthetic or masked data in development and test, and find and delete real records left there.
- **Manage test credentials:** Keep dev and test passwords and storage keys in a secrets vault and rotate them like production. (based on inferred path)
- **Detect bulk exfiltration:** Alert on and block transfers of hundreds of gigabytes from cloud storage.

## References

- The Record, Canada's Alberta province says citizen data stolen during cyberattack (2026.12.17): https://therecord.media/canada-alberta-cyberattack-data
- MobileSyrup(Daily Hive), Estimated 350,000 people impacted by Alberta cyber breach (2026.12.21): https://mobilesyrup.com/2026/12/21/alberta-cyber-breach-potential-impact-350000-people/
- PPC Land, Alberta's 500GB breach came from a test system holding real people's data (2026.12): https://ppc.land/albertas-500gb-breach-came-from-a-test-system-holding-real-peoples-data/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
