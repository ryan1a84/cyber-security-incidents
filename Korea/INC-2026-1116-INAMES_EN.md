# [Incident Record] INAMES (아이네임즈) (.kr domain registrar and web hosting)

> Summary: 212 support attachments, including 35 business certificates and 12 bank account records. File upload and view flaw in the support board.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-INAMES |
| Target | INAMES (아이네임즈) (.kr domain registrar and web hosting) |
| Category | Domestic |
| Occurred | 11.12 |
| Disclosed | 11.16 |
| Type | Web vulnerability |
| Damage | 212 support attachments, including 35 business certificates and 12 bank account records |
| Cause | File upload and view flaw in the support board |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 11.12: The attacker reached files customers attached to support posts. [Reported]
- 11.16: A notice was posted. It lists 169 customer records, 35 business certificates and 12 bank records, with overlaps. [Reported]
- On 12.16 a DDoS attack disrupted some services. [Reported]

## 2. Attack Techniques

- A file upload and view flaw in the support board was exploited. [Reported] ([Byline Network, INAMES hack and DDoS (2026.12.29)](https://byline.network/2026/12/29-597/))
- Where we looked: Byline Network, a tracking site.

## 3. Prevention Checkpoints

- **Attachments:** Require login and author checks on attachment URLs.
- **Documents:** Delete business certificates and bankbook copies once checked.

## References

- Byline Network, INAMES hack and DDoS (2026.12.29): https://byline.network/2026/12/29-597/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
