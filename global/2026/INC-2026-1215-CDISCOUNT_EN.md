# [Incident Record] Cdiscount (online marketplace, France)

> Summary: Login passwords, birth dates, addresses (count undisclosed). Malicious act on the site capturing inputs (likely skimming).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-CDISCOUNT |
| Target | Cdiscount (online marketplace, France) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.15 |
| Type | Data leak |
| Damage | Login passwords, birth dates, addresses (count undisclosed) |
| Cause | Malicious act on the site capturing inputs (likely skimming) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Distribution integrity (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- French marketplace Cdiscount told customers on Dec 15 of a malicious external act on its website. [Reported]
- Login emails, passwords, names, birth dates and addresses may be exposed. It says its information system was not breached. [Reported]

## 2. Attack Techniques

- It looks like web skimming with an injected script copying typed inputs, but the company has not confirmed this. [Inferred] ([Next, Le brief du 16 décembre 2026 (2026.12)](https://next.ink/briefs/le-brief-du-16-decembre-2026/))
- The intrusion method and vulnerability type are undisclosed. [Inferred] ([Next, Le brief du 16 décembre 2026 (2026.12)](https://next.ink/briefs/le-brief-du-16-decembre-2026/))
- Where we looked: Next.

## 3. Prevention Checkpoints

- **Check web apps:** Test shops, plugins and other public web apps regularly and monitor payment pages for tampering.
- **Password reset:** Even if only hashes leaked, force a reset and turn on login throttling and MFA.
- **Control scripts:** Allow only approved scripts on login and payment pages with a content security policy and watch for changes. (based on inferred path)

## References

- Next, Le brief du 16 décembre 2026 (2026.12.16): https://next.ink/briefs/le-brief-du-16-decembre-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
