# [Incident Record] Diputación de Badajoz (shared IT for municipalities, Spain)

> Summary: IT for all municipalities in the province down for about a week; leak status undisclosed. Preventive shutdown after a cyberattack; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-DIPUTACION-BADAJOZ |
| Target | Diputación de Badajoz (shared IT for municipalities, Spain) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.21 |
| Type | Service outage |
| Damage | IT for all municipalities in the province down for about a week; leak status undisclosed |
| Cause | Preventive shutdown after a cyberattack; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.21: The provincial council announced the attack and suspended all IT services for municipalities. [Reported]
- Villafranca de los Barros lost its resident register, e-services, contracting and accounting, and extended administrative deadlines. [Reported]
- 12.29: Municipal services were back. The council's own e-services and tax collection body were still being restored. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([La Portada de Extremadura, Badajoz council suffers cyberattack (2026.12.21)](https://www.laportadadeextremadura.com/badajoz/provincia-badajoz-portada-extremadura/la-diputacion-de-badajoz-sufre-un-ciberataque-y-suspende-todos-los-servicios-informaticos-que-presta-a-los-ayuntamientos_10611_102.html))
- Where we looked: La Portada de Extremadura, Onda Cero Sur, La Gaceta Independiente.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Municipalities on shared IT need a paper process for registers and filings.
- **Separation:** Split shared IT by municipality so each can be cut and restored alone.

## References

- La Portada de Extremadura, Badajoz council suffers cyberattack (2026.12.21): https://www.laportadadeextremadura.com/badajoz/provincia-badajoz-portada-extremadura/la-diputacion-de-badajoz-sufre-un-ciberataque-y-suspende-todos-los-servicios-informaticos-que-presta-a-los-ayuntamientos_10611_102.html
- Onda Cero Sur, municipal IT restored (2026.12.29): https://ondacerosur.es/2026/12/resuelto-ciberataque-a-la-diputacion-de-badajoz/
- La Gaceta Independiente, Villafranca extends deadlines (2026.12.29): https://lagacetaindependiente.com/2026/12/29/villafranca-de-los-barros-amplia-los-plazos-administrativos-tras-un-ciberataque-que-dejo-inoperativos-los-sistemas-municipales/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
