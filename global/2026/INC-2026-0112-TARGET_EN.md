# [Incident Record] Target (USA)

> Summary: Internal source code and development documents published on Gitea; employees confirmed they were genuine. How it happened is undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0112-TARGET |
| Target | Target (USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.12 |
| Type | Source code leak |
| Damage | Internal source code and development documents published (attacker claims 860GB) |
| Cause | How the leak happened is undisclosed (breach or insider unclear) |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- BleepingComputer reported that internal source code and development documents of US retailer Target were posted to Gitea repositories on January 12, and several employees confirmed they were genuine [Reported]. Target did not respond to inquiries.

## 2. Attack Techniques

- On January 12, several repositories containing Target internal code and development documents were posted to Gitea. [Reported] ([Security Magazine, Target's source code confirmed stolen: Why does this matter? (2026.1)](https://www.securitymagazine.com/articles/102075-targets-source-code-confirmed-stolen-why-does-this-matter))
- The attacker claimed the total volume was about 860GB. [Claimed] ([Security Magazine, Target's source code confirmed stolen: Why does this matter? (2026.1)](https://www.securitymagazine.com/articles/102075-targets-source-code-confirmed-stolen-why-does-this-matter))
- As of January 13, several employees confirmed the material was genuine, and Target took down the files and blocked external access to its Git server. [Reported] ([Security Magazine, Target's source code confirmed stolen: Why does this matter? (2026.1)](https://www.securitymagazine.com/articles/102075-targets-source-code-confirmed-stolen-why-does-this-matter))
- Whether it was a breach or an insider leak has not been revealed. [Reported] ([Security Magazine, Target's source code confirmed stolen: Why does this matter? (2026.1)](https://www.securitymagazine.com/articles/102075-targets-source-code-confirmed-stolen-why-does-this-matter))
- The intrusion method and vulnerability type are undisclosed. Where we looked: Security Magazine (citing BleepingComputer's 1.12 report), Security Magazine January roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking whether the internal Git server is exposed externally, and its access accounts and tokens.
- **Code repository monitoring:** Log bulk repository clones and downloads per account and set alerts on abnormal volumes.
- **Secrets cleanup:** Find and revoke keys and passwords embedded in code, and move them to a secrets management tool.

## References

- Security Magazine, Target's source code confirmed stolen: Why does this matter? (2026.1): https://www.securitymagazine.com/articles/102075-targets-source-code-confirmed-stolen-why-does-this-matter
- Security Magazine, 7 data breaches, exposures to know about: January 2026 (2026.2): https://www.securitymagazine.com/articles/102110-7-data-breaches-exposures-to-know-about-january-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
