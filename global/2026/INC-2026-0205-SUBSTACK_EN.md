# [Incident Record] Substack (US)

> Summary: User emails and phone numbers leaked; scale undisclosed. Unauthorized access due to a system flaw; details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0205-SUBSTACK |
| Target | Substack (US) |
| Category | Overseas |
| Occurred | 2025.10 |
| Disclosed | 2.5 |
| Type | Data leak |
| Damage | User emails and phone numbers leaked; scale undisclosed |
| Cause | Unauthorized access due to a system flaw; details undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Newsletter platform Substack announced that, due to a system problem, a third party accessed user emails, phone numbers and some metadata [Official]. It was discovered on February 3, but the data dated from October 2025, and the hacker claimed it covered about 700,000 people [Claimed].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- CEO Chris Best said that due to a 'system problem' a third party gained unauthorized access to limited user data, and that the problem was fixed. [Official] ([The Record, Substack data breach notification (2026.2)](https://therecord.media/substack-data-breach-notification))
- He said it was discovered on February 3 and the leaked data was as of October 2025. He said card numbers, passwords and financial information were not leaked. [Official] ([The Record, Substack data breach notification (2026.2)](https://therecord.media/substack-data-breach-notification))
- The hacker claimed to have even the names, user IDs, Stripe IDs and profile information of about 700,000 people, but this has not been confirmed. [Claimed] ([The Record, Substack data breach notification (2026.2)](https://therecord.media/substack-data-breach-notification))
- Where we looked: The Record (citing Substack notice), CM-Alliance February roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check that no API or admin function returning user contact details is missing permission checks.
- **Detection delay:** Data from October 2025 was discovered in February of the following year. Log bulk lookups of the contact table and set alerts.

## References

- The Record, Substack data breach notification (2026.2): https://therecord.media/substack-data-breach-notification
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
