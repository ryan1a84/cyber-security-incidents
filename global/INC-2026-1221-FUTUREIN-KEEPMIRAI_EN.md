# [Incident Record] Future Inn (business generative AI KeepMIRAI; Gunma Prefecture and others, Japan)

> Summary: 401 chat attachments taken, including 260 Gunma Enterprise Bureau counterparties. A flaw in how the AI service works was abused; type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-FUTUREIN-KEEPMIRAI |
| Target | Future Inn (business generative AI KeepMIRAI; Gunma Prefecture and others, Japan) |
| Category | Overseas |
| Occurred | 12.17 |
| Disclosed | 12.21 |
| Type | Supply chain |
| Damage | 401 chat attachments taken, including 260 Gunma Enterprise Bureau counterparties |
| Cause | A flaw in how the AI service works was abused; type undisclosed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- Night of 12.17: Unauthorized access took place. It was found on 12.18 and the service stopped. [Reported]
- 1,000 file names were exposed and 401 files downloaded, including ten or more confidential client files. [Reported]
- On 12.25 Gunma's Enterprise Bureau announced 260 counterparties (50 personal): names, addresses, phones, bank accounts. [Official]

## 2. Attack Techniques

- The company says a flaw in the service mechanism was abused. The type is undisclosed. [Reported] ([@SOHO, KeepMIRAI unauthorized access summary (2026.12.26, citing the company)](https://atsoho.com/blog/keepmirai-future-inn-unauthorized-access))
- Gunma data leaked because contractor staff attached work files to the AI chat. [Inferred] ([Gunma Prefecture, leak caused by unauthorized access at a contractor (2026.12.25)](https://www.pref.gunma.jp/site/houdou/788405.html))
- Where we looked: Gunma release, @SOHO. The Future Inn notices were not read.

## 3. Prevention Checkpoints

- **AI chat attachments:** Ban client files and auto-delete uploads after a day.
- **Contracts:** Get the names and retention periods of AI services your contractors use.

## References

- Gunma Prefecture, leak caused by unauthorized access at a contractor (2026.12.25): https://www.pref.gunma.jp/site/houdou/788405.html
- @SOHO, KeepMIRAI unauthorized access summary (2026.12.26, citing the company): https://atsoho.com/blog/keepmirai-future-inn-unauthorized-access

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
