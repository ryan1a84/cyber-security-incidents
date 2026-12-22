# [Incident Record] Nintendo of America (TinyPulse employee survey, US)

> Summary: Some employees' internal survey content leaked. Breach of outsourced HR survey service (TinyPulse).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0615-NINTENDO-TINYPULSE |
| Target | Nintendo of America (TinyPulse employee survey, US) |
| Category | Overseas Game Company |
| Occurred | 6.13 |
| Disclosed | 6.15 |
| Type | Data leak |
| Damage | Some employees' internal survey content leaked |
| Cause | Breach of outsourced HR survey service (TinyPulse) |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- TinyPulse (WebMD Health Services), the employee survey SaaS used by Nintendo of America, was breached and employee survey data was taken [Official].
- Nintendo said its own systems and customer and financial information were not affected [Official].
- This is an outsourced processor incident through an HR SaaS, not the game service. Internal SaaS used by game companies also becomes attack surface [Inferred].

## 2. Attack Techniques

- On June 15, 'ShadowByt3$' claimed it stole 859MB of Nintendo employee data on June 13 and demanded USD 2 million. [Claimed] ([Nintendo Life, Hacker group claims to have stolen Nintendo data, posts $2 million ransom (2026.6)](https://www.nintendolife.com/news/2026/06/hacker-group-claims-to-have-stolen-nintendo-data-posts-usd2-million-ransom))
- The data was reported to have come through TinyPulse, WebMD Health Services' employee engagement and feedback service. [Reported] ([Nintendo Life, Hacker group claims to have stolen Nintendo data, posts $2 million ransom (2026.6)](https://www.nintendolife.com/news/2026/06/hacker-group-claims-to-have-stolen-nintendo-data-posts-usd2-million-ransom))
- Nintendo of America said it was aware of an issue with TinyPulse, an external service used for internal employee surveys, that its own systems were not breached, and that there was no access to customer or financial information. [Official] ([BleepingComputer, Nintendo confirms data stolen in WebMD subsidiary cyberattack (2026.6)](https://bleepingcomputer.com/news/security/nintendo-confirms-data-stolen-in-webmd-subsidiary-cyberattack))
- It said the leaked scope was some employees' internal survey content, mostly data from several years ago. [Official] ([BleepingComputer, Nintendo confirms data stolen in WebMD subsidiary cyberattack (2026.6)](https://bleepingcomputer.com/news/security/nintendo-confirms-data-stolen-in-webmd-subsidiary-cyberattack))
- The attacker claimed to also have bank transaction records, W-9 forms and employee IDs, but this was not confirmed; it later posted leak links. [Claimed] ([BleepingComputer, Nintendo confirms data stolen in WebMD subsidiary cyberattack (2026.6)](https://bleepingcomputer.com/news/security/nintendo-confirms-data-stolen-in-webmd-subsidiary-cyberattack))
- On the TinyPulse side, the intrusion method and vulnerability type are undisclosed.
- Where we looked: BleepingComputer, Nintendo Life, cm-alliance June 2026 incident roundup.

## 3. Prevention Checkpoints

- **HR SaaS:** Minimize data passed to employee survey/evaluation SaaS and put retention periods in the contract.
- **Outsourced processor notification:** When a leak claim against an outsourced processor appears, immediately cut integration accounts and API keys and confirm the scope of exfiltration.

## References

- BleepingComputer, Nintendo confirms data stolen in WebMD subsidiary cyberattack (2026.6.18): https://bleepingcomputer.com/news/security/nintendo-confirms-data-stolen-in-webmd-subsidiary-cyberattack
- Nintendo Life, Hacker group claims to have stolen Nintendo data, posts $2 million ransom (2026.6.16): https://www.nintendolife.com/news/2026/06/hacker-group-claims-to-have-stolen-nintendo-data-posts-usd2-million-ransom

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, game table
