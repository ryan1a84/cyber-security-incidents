# [Incident Record] DENSO (덴소) (Italian and Moroccan group companies, Japan)

> Summary: Illegal access to the networks of Italian and Moroccan group companies; possible data leak. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0430-DENSO |
| Target | DENSO (Italian and Moroccan group companies, Japan) |
| Category | Overseas |
| Occurred | 3.28 |
| Disclosed | 4.30 |
| Type | Data leak |
| Damage | Group company network breached; possible leak of internal and business partner information |
| Cause | Illegal access by a third party; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japanese auto parts maker DENSO announced that a third party illegally accessed the networks of its Italian and Moroccan group companies [Official]. No major impact on production or deliveries was confirmed, and Qilin claimed the attack [Claimed].

## 2. Attack Techniques

- Upon recognizing unauthorized access on March 28, the company set up a response team and worked with external experts on containment and investigation. [Official] ([DENSO, Notice of Unauthorized Access to Group Company (2026.4.30)](https://www.denso.com/global/en/news/newsroom/2026/20260430-g01/))
- It said it could not rule out that some DENSO-related information and business partner information was taken. [Official] ([DENSO, Notice of Unauthorized Access to Group Company (2026.4.30)](https://www.denso.com/global/en/news/newsroom/2026/20260430-g01/))
- The Qilin ransomware group claimed the attack. [Claimed] ([BlackFog, The State of Ransomware: April 2026 (2026.4 roundup)](https://blackfog.com/the-state-of-ransomware-april-2026))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: DENSO notice, BlackFog April ransomware roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking externally exposed devices and remote access accounts at overseas group companies.
- **Limiting damage:** Minimize access between overseas subsidiary networks and headquarters/production networks.

## References

- DENSO, Notice of Unauthorized Access to Group Company (2026.4.30): https://www.denso.com/global/en/news/newsroom/2026/20260430-g01/
- BlackFog, The State of Ransomware: April 2026 (2026.4 roundup): https://blackfog.com/the-state-of-ransomware-april-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
