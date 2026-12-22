# [Incident Record] Great Books (그레이트북스)

> Summary: Undisclosed, including encrypted passwords. Member DB leaked; cause undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-GREATBOOKS |
| Target | Great Books |
| Category | Domestic |
| Occurred | 12.3 |
| Disclosed | 12.4 |
| Type | Unauthorized access |
| Damage | Undisclosed, including encrypted passwords |
| Cause | Member DB leaked; cause undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- In section 3.8 of the report, this is covered together under the 'Public Prosecution Service (공소청) · Great Books · T'order (티오더)' entry. All three disclosed only unauthorized external access and did not reveal the path [Official]. At T'order, even store owners' store account IDs and passwords were among the leaked items, so owners who use the same password on other services face a risk of further damage [Inferred].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu (데일리시큐), Great Books leak (2026.12.4) — cause, path and password encryption method undisclosed; search "Great Books personal data leak hacking cause"; search: Great Books hacking personal data leak circumstances password; search: Great Books personal data leak incident notice members; search: Great Books ransomware / dark web / hacker claims; ASEC Ransom & Dark Web Issues November–December list — no mention of Great Books

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the web services that reach the member DB and the admin access paths.
- **Password storage:** Confirm that member passwords are stored as salted one-way hashes.

## References

- Dailysecu, Great Books leak (2026.12.4): https://www.dailysecu.com/news/articleView.html?idxno=209968

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 · 3.8 · 4.5
