# [Incident Record] Orange County Fire Authority (OCFA, California, USA)

> Summary: Public website down; 911 response and staff data unaffected. Unauthorized activity on public website, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-OC-FIRE-AUTHORITY |
| Target | Orange County Fire Authority (OCFA, California, USA) |
| Category | Overseas |
| Occurred | 12.8 detected |
| Disclosed | 12.17 |
| Type | Unauthorized access |
| Damage | Public website down; 911 response and staff data unaffected |
| Cause | Unauthorized activity on public website, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The Orange County Fire Authority in California found unauthorized activity on its public website on December 8 and acknowledged it on December 17 after press questions. [Reported]
- The main site was replaced with a backup page. It said 911 response was unaffected and no staff personal data was accessed. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Voice of OC, OC Fire Authority Hacked, Officials Say Emergency Response Not Impacted (2026.12)](https://voiceofoc.org/2026/12/oc-fire-authority-hacked-officials-say-emergency-response-not-impacted/))
- Where we looked: Voice of OC.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check for webshells and altered files before reopening the website.
- **Disclosure rule:** Public agencies should set a rule to announce website breaches within days even when residents seem unaffected.

## References

- Voice of OC, OC Fire Authority Hacked, Officials Say Emergency Response Not Impacted (2026.12.17): https://voiceofoc.org/2026/12/oc-fire-authority-hacked-officials-say-emergency-response-not-impacted/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
