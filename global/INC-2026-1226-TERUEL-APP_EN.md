# [Incident Record] City of Teruel (Teruel Contigo citizen app, Spain)

> Summary: App users' identity data, contacts and passwords exposed; scale undisclosed. Breach at the app operator; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1226-TERUEL-APP |
| Target | City of Teruel (Teruel Contigo citizen app, Spain) |
| Category | Overseas |
| Occurred | 2026.9 |
| Disclosed | 12.26 |
| Type | Data leak |
| Damage | App users' identity data, contacts and passwords exposed; scale undisclosed |
| Cause | Breach at the app operator; method undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- The breach took place in September. On 12.21 the company told the city it had tightened security, and the city asked for details. [Reported]
- It was reported on 12.26. The city told users to change reused passwords. [Reported]

## 2. Attack Techniques

- The company handling app data reported the fixes, so we read this as a breach on its side. The method is undisclosed. [Inferred] ([Eco de Zaragoza, breach in Teruel Contigo app (2026.12.26)](https://ecodezaragoza.tv/alerta-informatica-en-teruel-y-aragon-una-brecha-en-la-app-teruel-contigo-y-un-hackeo-en-telegram-ponen-en-aviso-a-las-instituciones/))
- Where we looked: Eco de Zaragoza, Datos Filtrados.

## 3. Prevention Checkpoints

- **Outsourced apps:** Put a notification deadline in the contract. Here it took about three months.

## References

- Eco de Zaragoza, breach in Teruel Contigo app (2026.12.26): https://ecodezaragoza.tv/alerta-informatica-en-teruel-y-aragon-una-brecha-en-la-app-teruel-contigo-y-un-hackeo-en-telegram-ponen-en-aviso-a-las-instituciones/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
