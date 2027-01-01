# [Incident Record] Caixa Geral de Depósitos (state-owned bank, Portugal)

> Summary: Bank website and app suspended, cards kept working. Cyberattack detected, precautionary shutdown, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1220-CAIXA-GERAL-DEPOSITOS |
| Target | Caixa Geral de Depósitos (state-owned bank, Portugal) |
| Category | Overseas |
| Occurred | 12.20 |
| Disclosed | 12.20 |
| Type | Service outage |
| Damage | Bank website and app suspended, cards kept working |
| Cause | Cyberattack detected, precautionary shutdown, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Portugal's state-owned bank CGD detected a cyberattack on Dec 20 and suspended its website and app as a precaution. [Reported]
- Debit and credit cards worked normally, and it found no evidence that customer data or accounts were breached. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([The Paypers, Caixa Geral de Depósitos suspends app after cyberattack (2026.12)](https://thepaypers.com/fraud-and-fincrime/news/caixa-geral-de-depositos-suspends-app-after-cyberattack))
- Where we looked: The Paypers.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, cut internet-facing admin pages and remote access, and rehearse network isolation.
- **Fallback channel:** Decide in advance on temporary channels and deadline extensions for when online services go down.
- **Agree on shutdown criteria:** Fix criteria and approvers for taking online banking down and back up, to save decision time.

## References

- The Paypers, Caixa Geral de Depósitos suspends app after cyberattack (2026.12.21): https://thepaypers.com/fraud-and-fincrime/news/caixa-geral-de-depositos-suspends-app-after-cyberattack

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
