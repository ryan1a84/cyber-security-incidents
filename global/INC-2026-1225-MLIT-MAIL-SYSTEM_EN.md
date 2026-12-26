# [Incident Record] Ministry of Land, Infrastructure, Transport and Tourism (mail system, Japan)

> Summary: Some staff emails viewed, personal data possibly leaked. Unauthorized access to mail system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-MLIT-MAIL-SYSTEM |
| Target | Ministry of Land, Infrastructure, Transport and Tourism (mail system, Japan) |
| Category | Overseas |
| Occurred | 12.16 |
| Disclosed | 12.25 |
| Type | Unauthorized access |
| Damage | Some staff emails viewed, personal data possibly leaked |
| Cause | Unauthorized access to mail system, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The ministry announced on December 25 that its mail system had been accessed on December 16 and that some staff emails may have been viewed by a third party. [Reported]
- Personal data in the emails may have leaked. The number of people is not given in the public part of the article. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([NHK, MLIT mail system accessed, personal data may have leaked (2026.12)](https://news.web.nhk/newsweb/na/nd-20261225de97520))
- Where we looked: NHK (only the opening of the article is public).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once the path is known, agencies on the same mail product should check access logs and updates.
- **Personal data in mail:** Exchange applications and lists through expiring shared storage instead of attachments.

## References

- NHK, MLIT mail system accessed, personal data may have leaked (2026.12.25): https://news.web.nhk/newsweb/na/nd-20261225de97520

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
