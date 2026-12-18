# [Incident Record] Taiwan government agencies (attack using AI agents, Taiwan)

> Summary: Civil servant account passwords and Ministry of Justice personnel records stolen. Hybrid human + AI agent attack, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0812-TAIWAN-GOV-AI |
| Target | Taiwan government agencies (attack using AI agents, Taiwan) |
| Category | Overseas |
| Occurred | July |
| Disclosed | 8.12 |
| Type | APT/data leak |
| Damage | Civil servant account passwords and Ministry of Justice personnel records stolen |
| Cause | Hybrid human + AI agent attack, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Taiwan's Ministry of Digital Affairs said it detected 'abnormal attacks' targeting government agencies in July, using a method that mixed manual human work with AI agent attacks [Official]. Israeli security firm Dream disclosed an AI agent campaign in the same period targeting Asian governments (including a Ministry of Justice and a nuclear safety agency) [Reported].

## 2. Attack Techniques

- The Ministry of Digital Affairs said it detected abnormal attacks in July and its affiliated National Institute of Cyber Security issued alerts from July 20. [Official] ([Taipei Times (Reuters), AI-driven hacking campaign targets Taiwan government agencies (2026.08)](https://www.taipeitimes.com/News/front/archives/2026/08/13/2003862438))
- The attack was a hybrid mixing manual work with attacks assisted by AI agents such as 'Open Claw', and the origin was described only as 'overseas'. [Official] ([Taipei Times (Reuters), AI-driven hacking campaign targets Taiwan government agencies (2026.08)](https://www.taipeitimes.com/News/front/archives/2026/08/13/2003862438))
- Dream said multiple AI agents collaborated to scan a nuclear safety agency for vulnerabilities over 4 days, and extracted dozens of civil servant passwords and Ministry of Justice personnel records. [Reported] ([Taipei Times (Reuters), AI-driven hacking campaign targets Taiwan government agencies (2026.08)](https://www.taipeitimes.com/News/front/archives/2026/08/13/2003862438))
- The initial intrusion method and exploited vulnerability are undisclosed.
- Where we looked: Taipei Times (Reuters) report, citing the Ministry of Digital Affairs announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review vulnerability scan results for externally exposed assets and the MFA coverage of civil servant accounts.
- **Detection:** Build detection rules that group automated scans and login attempts concentrated in short periods separately from human attacks.

## References

- Taipei Times (Reuters), AI-driven hacking campaign targets Taiwan government agencies (2026.08.13): https://www.taipeitimes.com/News/front/archives/2026/08/13/2003862438

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
