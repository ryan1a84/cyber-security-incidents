# [Incident Record] Novocure (US)

> Summary: Tumor treatment device maker Novocure disclosed unauthorized access to information systems in an 8-K. About 1,400 patient IDs etc. leaked; treatment devices unaffected; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0901-NOVOCURE |
| Target | Novocure (US) |
| Category | Overseas |
| Occurred | Mid-August |
| Disclosed | 9.1 |
| Type | Data leak |
| Damage | Internal patient IDs of about 1,400 US patients; identifying information of fewer than 50 people |
| Cause | Unauthorized access to information systems; intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Novocure is a medical device maker that makes Tumor Treating Fields (TTFields) devices. In an 8-K (Item 8.01) on September 1, it disclosed that in mid-August it became aware, through a subsidiary, of unauthorized access to some information systems [Official].
- The leak consisted of about 1,400 internal IDs of US patients without names, identifying information of fewer than 50 patients in the western US, and contact details of medical staff and employees. It said there was no access to treatment devices and systems were operating normally [Official].

## 2. Attack Techniques

- It said it became aware of unauthorized access through a subsidiary in mid-August and that there was unauthorized access to some information systems. [Official] ([NovoCure, Form 8-K (Item 8.01) (2026.9)](https://www.sec.gov/Archives/edgar/data/1645113/000164511326000065/nvcr-20260901.htm))
- It said it would amend the filing under Item 1.05 if materiality is confirmed, and for now did not consider the operational and financial impact significant. [Official] ([NovoCure, Form 8-K (Item 8.01) (2026.9)](https://www.sec.gov/Archives/edgar/data/1645113/000164511326000065/nvcr-20260901.htm))
- One roundup says it was reportedly the work of ShinyHunters, but the company did not name the attacker. [Reported] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026))
- The intrusion method and vulnerability type are undisclosed. Where we looked: SEC 8-K, CM Alliance September roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review external access paths to systems holding patient IDs and identifying information, and subsidiary account permissions.
- **Subsidiary integration:** Monitor accounts and data integrations between subsidiaries and headquarters in one place.

## References

- NovoCure, Form 8-K (Item 8.01) (2026.9.1): https://www.sec.gov/Archives/edgar/data/1645113/000164511326000065/nvcr-20260901.htm
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
