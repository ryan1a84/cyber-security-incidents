# [Incident Record] Balearic Tax Agency ATIB (web server, Spain)

> Summary: Database access keys and e-seal certificate taken; some records viewed. Attack on the web server; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-BALEARIC-TAX-ATIB |
| Target | Balearic Tax Agency ATIB (web server, Spain) |
| Category | Overseas |
| Occurred | 12.9 |
| Disclosed | 12.16 |
| Type | Unauthorized access |
| Damage | Database access keys and e-seal certificate taken; some records viewed |
| Cause | Attack on the web server; method undisclosed |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.9 to 12.10: The web server was attacked. It was isolated the day it was detected. [Reported]
- No fraud with the stolen data is known. The certificates were revoked and a complaint filed. [Reported]
- Online filings due 12.8 to 12.16 carry no late surcharge. [Reported]

## 2. Attack Techniques

- The target was the web server, so we read this as a web attack. The method is undisclosed. [Inferred] ([Ultima Hora, database keys stolen from Balearic Tax Agency (2026.12.16)](https://www.ultimahora.es/noticias/local/2026/12/16/2770899/ciberataque-sustrae-claves-acceso-bases-datos-agencia-tributaria-balear.html))
- Where we looked: Ultima Hora.

## 3. Prevention Checkpoints

- **Key storage:** Keep database keys and seal certificates in a key manager, not in web server files.

## References

- Ultima Hora, database keys stolen from Balearic Tax Agency (2026.12.16): https://www.ultimahora.es/noticias/local/2026/12/16/2770899/ciberataque-sustrae-claves-acceso-bases-datos-agencia-tributaria-balear.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
