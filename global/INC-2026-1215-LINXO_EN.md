# [Incident Record] Linxo (account aggregation, Crédit Agricole group, France)

> Summary: 400,000 users: names, IBANs, balances, transactions. Malicious intrusion giving unauthorized access, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-LINXO |
| Target | Linxo (account aggregation, Crédit Agricole group, France) |
| Category | Overseas |
| Occurred | 12.14 |
| Disclosed | 12.15 |
| Type | Data leak |
| Damage | 400,000 users: names, IBANs, balances, transactions |
| Cause | Malicious intrusion giving unauthorized access, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Linxo, an account aggregation service owned by Crédit Agricole, was breached on Dec 14 and contained it by Dec 15. [Reported]
- Names, emails, IBANs, balances and transactions of 400,000 users leaked. Credentials for linked banks were not compromised, it says. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Next, Le brief du 16 décembre 2026 (2026.12)](https://next.ink/briefs/le-brief-du-16-decembre-2026/))
- Where we looked: Next.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with alerts on bulk queries and downloads from customer databases and reissue of external accounts and sessions.
- **Shorten transaction storage:** Cache transactions only briefly and store them apart from user identifiers.
- **Tailored scams:** Callers may know real transactions, so remind users that banks never ask for transfers by phone.

## References

- Next, Le brief du 16 décembre 2026 (2026.12.16): https://next.ink/briefs/le-brief-du-16-decembre-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
