# [Incident Record] Interbank (bank, Peru)

> Summary: Bank channels unavailable on Dec 20; number of users undisclosed. Bank shut channels after AI-powered threat, details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-INTERBANK-PERU |
| Target | Interbank (bank, Peru) |
| Category | Overseas |
| Occurred | 12.20 |
| Disclosed | 12.23 |
| Type | Service outage |
| Damage | Bank channels unavailable on Dec 20; number of users undisclosed |
| Cause | Bank shut channels after AI-powered threat, details undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On Dec 20 Interbank customers could not use the bank's channels normally. The bank first described it as preventive work. [Reported]
- It later said it had detected an AI-powered threat in its systems and shut the channels itself, and apologized for the late explanation. [Reported]
- The bank said accounts and financial products are secure. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Gestión, Interbank revela que apagó sus canales tras detectar ciberataque potenciado por IA (2026.12)](https://gestion.pe/tu-dinero/finanzas-personales/interbank-revela-que-apago-sus-canales-tras-detectar-ciberataque-potenciado-por-ia-noticia/))
- Where we looked: Gestión.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Compare admin account and transaction key use before and after the shutdown to fix the extent of access.
- **Prepare incident notices:** When channels are cut because of an attack, say so and give alternatives instead of calling it maintenance.
- **Partial shutdown design:** Split channels so essential functions such as card payments and ATMs can stay up.

## References

- Gestión, Interbank revela que apagó sus canales tras detectar ciberataque potenciado por IA (2026.12.23): https://gestion.pe/tu-dinero/finanzas-personales/interbank-revela-que-apago-sus-canales-tras-detectar-ciberataque-potenciado-por-ia-noticia/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
