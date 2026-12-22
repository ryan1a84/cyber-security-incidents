# [Incident Record] Kukje University of the Arts (국제예술대학교) (website)

> Summary: Members' names, contact numbers, IDs (email), encrypted passwords and addresses; scale undisclosed. Web shell uploaded to the website server (intrusion path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1022-KUKJE-ARTS-UNIV |
| Target | Kukje University of the Arts (website) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.22 |
| Type | Web shell upload |
| Damage | Members' names, contact numbers, IDs (email), encrypted passwords and addresses; scale undisclosed |
| Cause | Web shell uploaded to the website server (intrusion path undisclosed) |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.20: Hosting company Cafe24 (카페24) notified the school of signs of hacking on its website server. [Reported]
- 10.22: The school posted a personal data leak notice and apology on its website, announcing the leak of names, contact numbers, IDs (email), encrypted passwords and addresses. It reported to KISA and the Personal Information Protection Commission (PIPC). [Reported]
- 10.25: It was reported that a web shell malicious file was found on the compromised server, and that the school suspended website operation, strengthened file upload validation and changed server, DB and admin account passwords. Whether Cafe24 itself was compromised or other customers were affected was not confirmed. [Reported]

## 2. Attack Techniques

- A web shell (WebShell) malicious file was found on the compromised website server. [Reported] ([Dailysecu (데일리시큐), Kukje University of the Arts website hacked… member personal data leaked, web shell malicious file found (2026.10.25)](https://www.dailysecu.com/news/articleView.html?idxno=209045))
- Hosting company Cafe24 detected signs of hacking and notified the school. [Reported] ([Dailysecu, Kukje University of the Arts website hacked… member personal data leaked, web shell malicious file found (2026.10.25)](https://www.dailysecu.com/news/articleView.html?idxno=209045))
- Given that the school cited stronger file upload validation as a measure, the web shell appears to have come in through the upload function, but the initial intrusion time and path were not disclosed. [Inferred] ([Dailysecu, Kukje University of the Arts website hacked… member personal data leaked, web shell malicious file found (2026.10.25)](https://www.dailysecu.com/news/articleView.html?idxno=209045))

## 3. Prevention Checkpoints

- **Website upload function:** Validate extension, MIME type and execute permission on the server side, and block script execution in the upload directory. (based on inferred path)
- **Web server:** Regularly run web root file integrity checks and web shell detection to catch it before the hosting company notifies you.
- **Member DB:** Store passwords as salted one-way hashes and reduce stored items such as unnecessary addresses.

## References

- Dailysecu, Kukje University of the Arts website hacked… member personal data leaked, web shell malicious file found (2026.10.25): https://www.dailysecu.com/news/articleView.html?idxno=209045

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
