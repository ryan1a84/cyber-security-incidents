# [Incident Record] City of Omaha and Douglas County (Nebraska, USA)

> Summary: City and county IT and phones down, data theft confirmed. NemesIIS flaw exploited in shared IT network.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-OMAHA-DOUGLAS-COUNTY |
| Target | City of Omaha and Douglas County (Nebraska, USA) |
| Category | Overseas |
| Occurred | 12.13 |
| Disclosed | 12.14 |
| Type | Ransomware |
| Damage | City and county IT and phones down, data theft confirmed |
| Cause | NemesIIS flaw exploited in shared IT network |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 13 the IT network shared by Omaha and Douglas County was attacked, taking down internet, phones and police systems. 911 emergency calls kept working. [Reported]
- In a joint statement, the mayor and county board chair confirmed ransomware and data theft. Omaha has about 488,000 residents; what was taken is still being analyzed. [Reported]
- The INC ransomware group claimed the attack and threatened to leak data within six days unless paid. [Claimed]

## 2. Attack Techniques

- DOTComm, the shared IT agency, said attackers entered the shared network through NemesIIS, a critical flaw in a Microsoft framework. [Reported] ([News From The States, Omaha cyberattack linked to others targeting state and local governments (2026.12)](https://www.newsfromthestates.com/article/omaha-cyberattack-linked-others-targeting-state-and-local-governments))
- Where we looked: The Record, News From The States.

## 3. Prevention Checkpoints

- **Patch NemesIIS now:** Find and patch every internet-facing IIS server, and treat late-patched ones as compromised until checked for webshells.
- **Segment shared networks:** Split shared government networks by agency and function so one web server breach does not reach police and phones.
- **Offline backups:** Keep backups of shared servers off the domain and rehearse the restore order.

## References

- The Record, City of Omaha confirms ransomware attack as states declare cyber emergencies (2026.12.23): https://therecord.media/omaha-cyberattack-ransomware-nebraska
- News From The States, Omaha cyberattack linked to others targeting state and local governments (2026.12.17): https://www.newsfromthestates.com/article/omaha-cyberattack-linked-others-targeting-state-and-local-governments

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
