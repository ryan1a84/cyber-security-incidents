# [Incident Record] Musashino University (school corporation server, Japan)

> Summary: Ransomware on a server managed by the corporation, exfiltration of shared folder files confirmed. Operations maintained by restoring from backup.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0630-MUSASHINO-UNIV |
| Target | Musashino University (school corporation server, Japan) |
| Category | Overseas |
| Occurred | 6.15 |
| Disclosed | 6.30 |
| Type | Ransomware |
| Damage | Shared folder files exfiltrated, including names and addresses, scale undisclosed |
| Cause | Ransomware after unauthorized server access, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A server managed by the Musashino University corporation was accessed without authorization on June 15 and infected with ransomware [Official].
- Data was restored from backups, so academic operations did not stop [Official].
- In its second report in September, it said external forensics found that some shared folder files had been exfiltrated and contained names and addresses [Official].

## 2. Attack Techniques

- The university said, "On June 15, 2026, a server managed by this corporation was subjected to a cyberattack (unauthorized access) by a third party." [Official] ([Musashino University, Second report on ransomware damage (2026.9)](https://ef.musashino-u.ac.jp/news/20260907-8715.html))
- Forensics by an external security firm confirmed that several files in a shared folder had gone out. Affected people, items and counts are under investigation. [Official] ([Musashino University, Second report on ransomware damage (2026.9)](https://ef.musashino-u.ac.jp/news/20260907-8715.html))
- The first announcement date (6.30) is based on the Japan Cyber Watch list; we could not open the original of the university's first notice. [Reported] ([Japan Cyber Watch, Ransomware Attacks in Japan 2026: A Running List of Confirmed Cases (2026)](https://japancyberwatch.com/articles/japan-ransomware-attacks-2026-tracker))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Musashino University second report, Japan Cyber Watch list.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking patches on VPN and remote access appliances that reach the server, and account status.
- **Shared folders:** Narrow access permissions on shared folders containing personal data by job function, and monitor bulk copying.

## References

- Musashino University, Second report on ransomware damage (2026.9.7): https://ef.musashino-u.ac.jp/news/20260907-8715.html
- Japan Cyber Watch, Ransomware Attacks in Japan 2026: A Running List of Confirmed Cases (2026): https://japancyberwatch.com/articles/japan-ransomware-attacks-2026-tracker

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
