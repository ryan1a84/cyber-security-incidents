# [Incident Record] Dirección General de Tráfico (DGT, traffic authority, Spain)

> Summary: miDGT app and e-services limited, data theft unconfirmed. Cyberattack, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-SPAIN-DGT |
| Target | Dirección General de Tráfico (DGT, traffic authority, Spain) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.21 |
| Type | Service outage |
| Damage | miDGT app and e-services limited, data theft unconfirmed |
| Cause | Cyberattack, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The DGT, which handles licences and vehicle registration, announced a cyber incident on Dec 21 and warned that some services would be limited for days. [Official]
- The miDGT app and online office were limited; services are being restored step by step with the National Cryptologic Centre (CCN). [Reported]
- EFE, citing sources, reported entry on Dec 6 and over 100 files taken from the complaints database; the DGT has not confirmed any theft. [Reported]

## 2. Attack Techniques

- Sources cite a flaw in the website's chat service; the DGT has not confirmed this. [Reported] ([Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12)](https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([Ministry of the Interior, Comunicado de la Dirección General de Tráfico (DGT) (2026.12)](https://www.interior.gob.es/opencms/es/detalle/articulo/Comunicado-de-la-Direccion-General-de-Trafico-DGT-./))
- Where we looked: Interior Ministry notice, Andalucía Información.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, cut internet-facing admin pages and remote access, and rehearse network isolation.
- **Fallback channel:** Decide in advance on temporary channels and deadline extensions for when online services go down.
- **Isolate web add-ons:** Run add-ons such as chat in a zone separated from core databases. (based on inferred path)

## References

- Ministry of the Interior, Comunicado de la Dirección General de Tráfico (DGT) (2026.12.21): https://www.interior.gob.es/opencms/es/detalle/articulo/Comunicado-de-la-Direccion-General-de-Trafico-DGT-./
- Andalucía Información, Oleada de ciberataques: de la DGT a la Universidad de Córdoba (2026.12.24): https://www.andaluciainformacion.es/espana/ciberataques-espana-dgt-hacienda-universidad-cordoba-ia/202612240921463574526.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
