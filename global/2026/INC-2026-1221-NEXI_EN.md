# [Incident Record] Nexi (payment processor, Italy)

> Summary: Transaction and card data stolen, some CVVs (scale undisclosed). Unauthorized access to one of its systems, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-NEXI |
| Target | Nexi (payment processor, Italy) |
| Category | Overseas |
| Occurred | 12.10 detected |
| Disclosed | 12.21 |
| Type | Data leak |
| Damage | Transaction and card data stolen, some CVVs (scale undisclosed) |
| Cause | Unauthorized access to one of its systems, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Nexi detected unauthorized access to one of its systems on Dec 10 and published a notice on Dec 21. [Reported]
- Transaction and card data were stolen, with CVVs and contact details in some cases. The company says theft is established with a high degree of certainty. [Reported]
- It notified the regulator and card networks and stepped up fraud monitoring; no confirmed fraud is reported. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Tom's Hardware Italia, Nexi conferma il furto di dati delle carte, inclusi alcuni CVV (2026.12)](https://www.tomshw.it/altro/nexi-conferma-il-furto-di-dati-delle-carte-inclusi-alcuni-cvv))
- Where we looked: Tom's Hardware Italia, Punto Informatico.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with alerts on bulk queries and downloads from customer databases and reissue of external accounts and sessions.
- **Never keep CVV:** Do not retain CVV in any form after authorization, and check memory and logs where it may linger.
- **Fraud monitoring:** Hand the exposed card list to issuers at once for replacement and tighten card-not-present fraud rules.

## References

- Tom's Hardware Italia, Nexi conferma il furto di dati delle carte, inclusi alcuni CVV (2026.12.24): https://www.tomshw.it/altro/nexi-conferma-il-furto-di-dati-delle-carte-inclusi-alcuni-cvv
- Punto Informatico, Attacco a Nexi: rubati anche alcuni dati delle carte (CVV) (2026.12.24): https://www.punto-informatico.it/attacco-nexi-rubati-dati-carte-cvv/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
