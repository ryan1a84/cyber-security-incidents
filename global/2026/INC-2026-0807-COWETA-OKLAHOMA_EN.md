# [Incident Record] City of Coweta (Oklahoma, US)

> Summary: City hall computers, documents and finance systems encrypted; permits and card payments stopped. Ransomware (Anubis); path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0807-COWETA-OKLAHOMA |
| Target | City of Coweta (Oklahoma, US) |
| Category | Overseas |
| Occurred | 8.5 |
| Disclosed | 8.7 |
| Type | Ransomware |
| Damage | City hall computers, documents and finance systems encrypted; permits and card payments stopped |
| Cause | Ransomware (Anubis); path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 8.5: City systems went down. On 8.7 the city said it was ransomware. [Reported]
- The city refused to pay and chose to restore from off-site backup. 911, police and fire run on separate networks and were normal. [Reported]
- Card data is not kept on city servers and was not accessed, the city said. [Reported]

## 2. Attack Techniques

- Anubis ransomware encrypted documents and finance systems. The entry method is undisclosed. [Reported] ([KRMG, City of Coweta refuses to pay ransom (2026.8.10)](https://krmg.com/2026/08/10/city-of-coweta-refuses-to-pay-ransom-after-system-wide-cyberattack/))
- Where we looked: DysruptionHub, KRMG.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Test restores from off-site backup every quarter.

## References

- DysruptionHub, Coweta, Oklahoma, ransomware shuts down city computers (2026.8.7): https://dysruptionhub.com/coweta-oklahoma-ransomware-city-systems/
- KRMG, City of Coweta refuses to pay ransom (2026.8.10): https://krmg.com/2026/08/10/city-of-coweta-refuses-to-pay-ransom-after-system-wide-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
