# [Incident Record] Redsys (e-commerce payment gateway, Spain)

> Summary: About 500,000 cards: number, expiry and CVV possibly exposed. Intrusion into the online payment gateway, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-REDSYS |
| Target | Redsys (e-commerce payment gateway, Spain) |
| Category | Overseas |
| Occurred | 11.30 detected |
| Disclosed | 12.14 |
| Type | Data leak |
| Damage | About 500,000 cards: number, expiry and CVV possibly exposed |
| Cause | Intrusion into the online payment gateway, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Redsys, which runs Spain's card payment network, detected an attack on its e-commerce gateway on Nov 30 and disclosed it on Dec 14. [Reported]
- About 500,000 cards typed in at online shops (397,000 Spanish, 103,000 foreign) may have had number, expiry and CVV exposed. Cardholder names were reportedly not affected. [Reported]
- The Bank of Spain urged banks to identify affected clients, and consumer group OCU asked the regulator to examine the 14-day delay. [Reported]

## 2. Attack Techniques

- Only cards typed in manually were affected, which suggests the payment processing stage was exposed. [Inferred] ([Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12)](https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html))
- The intrusion method and vulnerability type are undisclosed. [Inferred] ([Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12)](https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html))
- Where we looked: Andalucía Información, Zamora News.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with alerts on bulk queries and downloads from customer databases and reissue of external accounts and sessions.
- **Never keep CVV:** Do not retain CVV in any form after authorization, and check memory and logs where it may linger.
- **Fraud monitoring:** Hand the exposed card list to issuers at once for replacement and tighten card-not-present fraud rules.

## References

- Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12.24): https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html
- Zamora News, De Redsys a Renfe, Hacienda, Aena o SEUR: la oleada de ciberataques (2026.12.21): https://www.zamoranews.com/internacional/redsys-renfe-hacienda-aena-seur-oleada-ciberataques-que-pone-alerta-millones-espanoles/20261221102038427820.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
