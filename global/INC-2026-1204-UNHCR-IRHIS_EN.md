# [Incident Record] UNHCR (refugee health information system iRHIS, international organization)

> Summary: 660,000 people, of whom 140,000 had health information. Exploitation of an iRHIS platform vulnerability; details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-UNHCR-IRHIS |
| Target | UNHCR (refugee health information system iRHIS, international organization) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.4 |
| Type | Data leak |
| Damage | 660,000 people, of whom 140,000 had health information |
| Cause | Exploitation of an iRHIS platform vulnerability; details undisclosed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The UN Refugee Agency (UNHCR) said iRHIS, which manages refugee health and nutrition data, was breached and information on 660,000 people in 11 countries was taken [Official].
- Of these, 140,000 people's records included sensitive health information [Official].

## 2. Attack Techniques

- In a statement on Friday, December 4, it said iRHIS was breached through a vulnerability. The vulnerability type and time of the attack are undisclosed. [Official] ([The Record, UNHCR says 660,000 impacted by data breach (2026.12)](https://therecord.media/unhcr-says-660000-impacted-data-breach-refugees))
- Names, emails, occupations, etc. of 660,000 people in 11 countries including Bangladesh, Kenya, Ethiopia and South Sudan were taken, and for 140,000 people this included health and medical care information. [Official] ([The Record, UNHCR says 660,000 impacted by data breach (2026.12)](https://therecord.media/unhcr-says-660000-impacted-data-breach-refugees))
- The attacker is unknown and no group has claimed the attack. [Reported] ([The Record, UNHCR says 660,000 impacted by data breach (2026.12)](https://therecord.media/unhcr-says-660000-impacted-data-breach-refugees))

## 3. Prevention Checkpoints

- **Health platform patching:** Review externally exposed segments of humanitarian health data platforms and set patch deadlines. (based on inferred path)
- **Separating health information:** Store refugee identity information and health records separately and detect bulk lookups.

## References

- The Record, UNHCR says 660,000 impacted by data breach (2026.12.7): https://therecord.media/unhcr-says-660000-impacted-data-breach-refugees

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
