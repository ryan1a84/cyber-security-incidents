# [Incident Record] NHG Health (public healthcare group CRM, Singapore)

> Summary: About 1.1M people: names, contacts, NRIC, chronic disease codes. Flaw in internet-facing survey app and misused session key.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-NHG-HEALTH |
| Target | NHG Health (public healthcare group CRM, Singapore) |
| Category | Overseas |
| Occurred | 2026.8-9 |
| Disclosed | 12.24 |
| Type | Data leak |
| Damage | About 1.1M people: names, contacts, NRIC, chronic disease codes |
| Cause | Flaw in internet-facing survey app and misused session key |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- NHG Health's CRM system was accessed three times in August and September 2026. It was found during a check on Dec 22 and disclosed on Dec 24. [Reported]
- Names, contacts, NRIC numbers, ages and chronic disease codes of about 1.1 million people were exposed. Medical and financial records were in separate systems. [Reported]
- No evidence of exfiltration or alteration was found and no ransom demanded. The case was reported to the cyber agency, privacy regulator and police. [Reported]

## 2. Attack Techniques

- Attackers used a weakness in the patient survey app and misused a session key to reach the CRM in an external cloud. [Reported] ([BleepingComputer, Singapore healthcare data breach impacts 1.1 million people (2026.12)](https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/))
- The valid session key made the activity hard to tell from authorized access, and it was found about three months later. [Reported] ([AsiaOne, NHG data breach (2026.12)](https://www.asiaone.com/singapore/nhg-data-breach))
- No further access was seen after an October security update. The health minister said it may have been an opportunistic attack using AI tools. [Reported] ([BleepingComputer, Singapore healthcare data breach impacts 1.1 million people (2026.12)](https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/))
- Where we looked: BleepingComputer, AsiaOne.

## 3. Prevention Checkpoints

- **Limit survey app rights:** Let public survey apps only write responses to the CRM, with no right to read customers.
- **Bind session keys:** Keep server session keys short-lived and bound to the issuing server.
- **Monitor CRM reads:** Alert when one session reads far more customers than usual.

## References

- BleepingComputer, Singapore healthcare data breach impacts 1.1 million people (2026.12): https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/
- AsiaOne, NHG data breach (2026.12.24): https://www.asiaone.com/singapore/nhg-data-breach

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
