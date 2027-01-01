# [Incident Record] IT vendor for Spanish local police (used by Benitatxell and Villena, Spain)

> Summary: People dealing with local police: identity, vehicle, fine and complaint data possibly leaked; scale undisclosed. Unauthorized access to the local police software vendor; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1230-SPAIN-LOCAL-POLICE-VENDOR |
| Target | IT vendor for Spanish local police (used by Benitatxell and Villena, Spain) |
| Category | Overseas |
| Occurred | 12.10–12.22 |
| Disclosed | 12.30 |
| Type | Supply chain |
| Damage | People dealing with local police: identity, vehicle, fine and complaint data possibly leaked; scale undisclosed |
| Cause | Unauthorized access to the local police software vendor; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.10–12.22: An outsider accessed the vendor's systems. [Official]
- Benitatxell announced it on 12.30 and Villena on 12.31. Villena called it a nationwide incident. [Official]
- Neither notice names the vendor. [Official]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([Benitatxell council, notice on the local police IT vendor incident (Spanish) (2026.12.30)](https://elpoblenoudebenitatxell.com/es/aviso-informativo-incidente-de-seguridad-en-el-proveedor-informatico-de-la-policia-local/))
- Where we looked: Benitatxell and Villena notices, Canfali.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Agencies that outsource police systems should request the vendor's remote access logs.
- **Fake fines:** Expect fake fine messages built on leaked data, and publicize only the official payment route.

## References

- Benitatxell council, notice on the local police IT vendor incident (Spanish) (2026.12.30): https://elpoblenoudebenitatxell.com/es/aviso-informativo-incidente-de-seguridad-en-el-proveedor-informatico-de-la-policia-local/
- Villena council, notice on a nationwide vendor incident (Spanish) (2026.12.31): https://www.villena.es/noticia/el-ayuntamiento-de-villena-alerta-de-posibles-comunicaciones-fraudulentas-tras-un-incidente-de-seguridad-de-alcance-nacional-que-afecta-a-una-empresa-proveedora-de-servicios-informaticos-a-policias-lo/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
