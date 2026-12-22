# [Incident Record] LCSI Institute (림스연구소) (Psychological Testing Website)

> Summary: Possible leak of member information and test usage history; scale undisclosed. Member DB accessed via a website vulnerability; malicious files installed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1025-LCSI |
| Target | LCSI Institute (Psychological Testing Website) |
| Category | Domestic |
| Occurred | 10.21 |
| Disclosed | 10.25 |
| Type | Web vulnerability |
| Damage | Possible leak of member information and test usage history; scale undisclosed |
| Cause | Member DB accessed via a website vulnerability; malicious files installed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.21–10.23: There was an illegal intrusion via a website security vulnerability; it was confirmed and blocked on the 23rd. [Official]
- 10.25: The institute posted a notice of a possible leak of member user IDs, encrypted passwords, names, contact details, addresses and dates of birth, corporate member information, and test application and usage history. It said no trace of actual exfiltration had been confirmed. [Official]
- 11.2: It was reported that the institute deleted the malicious files, changed DB and server access passwords, analyzed access records with the hosting provider, and reported to KISA. [Reported]

## 2. Attack Techniques

- The investigation found that external access to the member information database was possible through a website security vulnerability. The vulnerability type was not disclosed. [Reported] ([Dailysecu (데일리시큐), LCSI Institute hacking confirmed, concerns over leak of member personal information and test usage information (2026.11.2)](https://www.dailysecu.com/news/articleView.html?idxno=209242))
- The company said its measures included deleting malicious files and changing DB and server access passwords. [Reported] ([Dailysecu, LCSI Institute hacking confirmed, concerns over leak of member personal information and test usage information (2026.11.2)](https://www.dailysecu.com/news/articleView.html?idxno=209242))

## 3. Prevention Checkpoints

- **Website:** Patch weak points such as uploads and bulletin boards, and fully inspect web paths for leftover malicious files (web shells, etc.). (based on inferred path)
- **Hosting server:** Turn on file-change monitoring for web directories and anomaly detection for DB connections. (based on inferred path)
- **Members:** Advise members to change passwords and to beware of impersonation contacts using test usage history as bait.

## References

- Dailysecu, LCSI Institute hacking confirmed, concerns over leak of member personal information and test usage information (2026.11.2): https://www.dailysecu.com/news/articleView.html?idxno=209242

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
