# [Incident Record] Vanderbilt University (USA)

> Summary: Campus systems restricted, phased recovery (weeks expected). Undisclosed (BYOD group claims encryption and leak).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-VANDERBILT-UNIV |
| Target | Vanderbilt University (USA) |
| Category | Overseas |
| Occurred | Around 11.9 |
| Disclosed | 11.9 |
| Type | Ransomware |
| Damage | Campus systems restricted, phased recovery (weeks expected) |
| Cause | Undisclosed (BYOD group claims encryption and leak) |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Vanderbilt University announced a cybersecurity incident on November 9, restricted systems and is restoring them in phases [Official]. It said full recovery may take several weeks.
- The BYOD ransomware group claims it encrypted databases and stole more than 1 million SSNs, but the university has not confirmed this [Claimed].

## 2. Attack Techniques

- Wi-Fi, Okta (with MFA kept), Outlook, Brightspace, Zoom and others were restored first, while other systems were restricted. [Official] ([Malwarebytes, Vanderbilt restores systems after cyberattack as hackers claim data theft (2026.11)](https://www.malwarebytes.com/blog/news/2026/11/vanderbilt-restores-systems-after-cyberattack-as-hackers-claim-data-theft))
- The BYOD group claimed it took over domain controllers and obtained backups. [Claimed] ([Malwarebytes, Vanderbilt restores systems after cyberattack as hackers claim data theft (2026.11)](https://www.malwarebytes.com/blog/news/2026/11/vanderbilt-restores-systems-after-cyberattack-as-hackers-claim-data-theft))
- The intrusion method and vulnerability type are undisclosed. Where we looked: Malwarebytes, security media search. [Reported] ([Malwarebytes, Vanderbilt restores systems after cyberattack as hackers claim data theft (2026.11)](https://www.malwarebytes.com/blog/news/2026/11/vanderbilt-restores-systems-after-cyberattack-as-hackers-claim-data-theft))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing externally exposed remote access devices and admin accounts.
- **Backups:** Keep separate offline backups that cannot be erased even if domain controllers are taken over.

## References

- Malwarebytes, Vanderbilt restores systems after cyberattack as hackers claim data theft (2026.11.11): https://www.malwarebytes.com/blog/news/2026/11/vanderbilt-restores-systems-after-cyberattack-as-hackers-claim-data-theft

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
