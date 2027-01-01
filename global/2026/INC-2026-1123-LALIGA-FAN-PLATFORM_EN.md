# [Incident Record] LaLiga (fan service platform, Spain)

> Summary: Personal data of fans registered for digital services leaked, scale undisclosed. Access to a fan service platform shared by the league and clubs, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1123-LALIGA-FAN-PLATFORM |
| Target | LaLiga (fan service platform, Spain) |
| Category | Overseas |
| Occurred | 11.14~11.16 |
| Disclosed | 11.23 |
| Type | Data leak |
| Damage | Personal data of fans registered for digital services leaked, scale undisclosed |
| Cause | Access to a fan service platform shared by the league and clubs, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Spanish professional football league LaLiga announced that registered users' personal data was exfiltrated from a fan service platform shared by the league and some clubs [Official].
- Leaked items and the number of people were not disclosed in detail [Reported].

## 2. Attack Techniques

- The attack took place November 14~16, and the security team blocked it on the 16th. [Official] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))
- It said the breach was limited to that platform and other systems and match operations were not affected. [Official] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BankInfoSecurity weekly roundup, Cyber Management Alliance November roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing administrator accounts and external APIs of the platform shared by multiple clubs.
- **Per-club separation:** Separate each club's fan data so it cannot be viewed with another club's permissions.

## References

- BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11.26): https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
