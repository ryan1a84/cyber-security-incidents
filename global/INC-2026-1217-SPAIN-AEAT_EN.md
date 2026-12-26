# [Incident Record] Agencia Tributaria (AEAT, Form 289 help service, Spain)

> Summary: Mass lookups of names tied to tax IDs (count undisclosed). Unauthorized mass queries with valid agent certificates.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-SPAIN-AEAT |
| Target | Agencia Tributaria (AEAT, Form 289 help service, Spain) |
| Category | Overseas |
| Occurred | 12.4~9 |
| Disclosed | 12.17 |
| Type | Data leak |
| Damage | Mass lookups of names tied to tax IDs (count undisclosed) |
| Cause | Unauthorized mass queries with valid agent certificates |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- From Dec 4 to Dec 9 unauthorized mass queries ran on the tax agency's Form 289 help service; it was disclosed on Dec 17. [Reported]
- The function returned the name or company tied to a tax ID (NIF). Returns, bank accounts and passwords were not accessible, the agency says. [Reported]
- The agency shut the help service down. [Reported]

## 2. Attack Techniques

- Queries used valid electronic certificates of tax intermediaries, which are suspected to have been stolen. [Reported] ([Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12)](https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html))
- Known tax IDs were fed in to harvest matching real names in bulk. [Reported] ([Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12)](https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html))
- Where we looked: Andalucía Información, Zamora News.

## 3. Prevention Checkpoints

- **Block bulk lookups:** Put per-account limits and sequential-lookup detection on query pages and APIs to stop automated harvesting.
- **Control registry access:** Cap and purpose-check lookups made with partner certificates and accounts too.
- **Stolen certificates:** Bind intermediary certificates to devices and provide a channel to revoke them at once when theft is suspected.

## References

- Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12.24): https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html
- Zamora News, De Redsys a Renfe, Hacienda, Aena o SEUR: la oleada de ciberataques (2026.12.21): https://www.zamoranews.com/internacional/redsys-renfe-hacienda-aena-seur-oleada-ciberataques-que-pone-alerta-millones-espanoles/20261221102038427820.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
