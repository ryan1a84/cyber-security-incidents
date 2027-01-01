# [Incident Record] GMO Internet (Onamae.com Rental Server and ConoHa WING hosting, Japan)

> Summary: Two hosting services fully stopped until 12.20; sites rolled back to backup. Unauthorized access to some web servers, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-GMO-ONAMAE-CONOHA-WING |
| Target | GMO Internet (Onamae.com Rental Server and ConoHa WING hosting, Japan) |
| Category | Overseas |
| Occurred | 12.12 detected |
| Disclosed | 12.14 |
| Type | Service outage |
| Damage | Two hosting services fully stopped until 12.20; sites rolled back to backup |
| Cause | Unauthorized access to some web servers, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On the evening of December 12 GMO detected signs of intrusion on some Onamae.com Rental Server web servers, confirmed it on December 13 and stopped both that service and ConoHa WING. [Official]
- It rebuilt the server environment and restored from backups taken before 06:00 on December 12. Mail returned on December 14, websites came back in stages from December 17, and recovery finished on December 20. [Official]
- No leak of customer personal data has been confirmed, and whether data stored on customer servers was accessed is under investigation. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([GMO Internet notice (2026.12)](https://internet.gmo/info/news/6/))
- Where we looked: GMO Internet notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Hosting users should change all admin, FTP, database and CMS passwords and re-apply changes made after the backup.
- **Isolate shared hosting:** Strengthen per-customer isolation and segmentation so one compromised web server does not stop the whole fleet.
- **Off-site backup:** Keep business site backups outside the hosting provider and test restoring them.

## References

- GMO Internet notice (2026.12.17): https://internet.gmo/info/news/6/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
