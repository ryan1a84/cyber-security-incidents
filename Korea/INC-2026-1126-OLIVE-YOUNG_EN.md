# [Incident Record] CJ Olive Young (CJ올리브영)

> Summary: 790 people (639 employees, 106 vendor/partner staff, 45 customers). Unauthorized external access to an internal business system using an attacker-held account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1126-OLIVE-YOUNG |
| Target | CJ Olive Young |
| Category | Domestic |
| Occurred | 11.23 |
| Disclosed | 11.26 |
| Type | Business system intrusion |
| Damage | 790 people (639 employees, 106 vendor/partner staff, 45 customers) |
| Cause | Unauthorized external access to an internal business system using an attacker-held account |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Unauthorized external access to an internal business system using an attacker-held account
- Unauthorized access to the business system on 11.23; website notice on the 26th [Official]
- System isolated, attacker account deactivated, stored credentials replaced [Reported]
- Business system login method changed; reported to KISA and the PIPC [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: search: CJ Olive Young business system unauthorized access 790 people cause account takeover; Korea Times, Herald and HuffPost Korea articles (how the account was obtained not stated); ZDNet Korea 11.26 (how the account was obtained and system name not stated); TechM 11.26 (only states that all stored credentials were discarded and replaced); expanded search 'CJ Olive Young hacking attacker account login method change business system vendor'; search 'Olive Young hacking 790 people police investigation PIPC investigation cause' (no follow-up reports)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external login paths to internal business systems and account MFA. (based on inferred path)

## References

- Money Today Broadcasting (머니투데이방송), CJ Olive Young: personal data of 790 people leaked through unauthorized external access (2026.11.26): https://news.mtn.co.kr/article/2026112622451459286
- Wikitree (위키트리), CJ Olive Young business system breached, personal data of 790 people leaked (2026.11.27): https://www.wikitree.co.kr/articles/1178165

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
