# [Incident Record] Siheung Industry Promotion Agency (시흥산업진흥원) (old groupware mail)

> Summary: Data on firms and applicants in 3 staff mailboxes, possibly resident numbers and bankbooks; scale under investigation. Staff mail accounts breached in an old groupware kept for reference.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-SIHEUNG-SIDA |
| Target | Siheung Industry Promotion Agency (시흥산업진흥원) (old groupware mail) |
| Category | Domestic |
| Occurred | 12.8 |
| Disclosed | 12.31 |
| Type | Account takeover |
| Damage | Data on firms and applicants in 3 staff mailboxes, possibly resident numbers and bankbooks; scale under investigation |
| Cause | Staff mail accounts breached in an old groupware kept for reference |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.8 and 12.16: Logs show an outsider entering staff mail and downloading messages. [Reported]
- 12.16: Staff spotted odd logins and asked the vendor to block them. [Reported]
- 12.30 17:39: The vendor confirmed the leak. On 12.31 the agency reported to KISA and posted a notice. [Reported]

## 2. Attack Techniques

- The intruder used an old groupware left running after migration. How the accounts were obtained is undisclosed. [Reported] ([Kyeonggi Ilbo, Siheung agency old groupware hacked (2026.12.31)](https://www.kyeonggi.com/article/20261231580253))
- Where we looked: Kyeonggi Ilbo, a tracking site.

## 3. Prevention Checkpoints

- **Old systems:** Cut outside access to migrated groupware and keep only a read-only backup.
- **Mail attachments:** Do not collect IDs or bankbooks by mail, and delete those already received.

## References

- Kyeonggi Ilbo, Siheung agency old groupware hacked (2026.12.31): https://www.kyeonggi.com/article/20261231580253
- today-leaked, Siheung agency leak summary (2026.12.31): https://today-leaked.web.app/breach/sida-groupware-mail-2026-12/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
