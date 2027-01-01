# [Incident Record] DGFiP (cadastre.gouv.fr land register portal, France)

> Summary: Portal accounts and parcel, building and owner data stolen; scale undisclosed. Intrusion into the land register portal; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-FRANCE-CADASTRE |
| Target | DGFiP (cadastre.gouv.fr land register portal, France) |
| Category | Overseas |
| Occurred | 12.23 |
| Disclosed | 12.28 |
| Type | Data breach |
| Damage | Portal accounts and parcel, building and owner data stolen; scale undisclosed |
| Cause | Intrusion into the land register portal; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- Night of 12.23 to 12.24: The intrusion was detected. The portal was closed on the afternoon of 12.24. [Reported]
- 12.28: The economy ministry confirmed the theft. Personal and business spaces on impots.gouv.fr were not affected. [Reported]
- Tax and land data were breached twice last summer. On 12.10 the regulator CNIL ordered fixes for weak security. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([CyberAttaque, French land register hacked again (2026.12.28)](https://www.cyberattaque.org/le-cadastre-francais-de-nouveau-pirate-bercy-confirme-un-vol-de-donnees))
- Where we looked: CyberAttaque, Mallory. BFMTV would not open.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Reset account rights and daily query limits on lookup portals.
- **Repeat breaches:** After the first case, check every system that holds the same data.

## References

- CyberAttaque, French land register hacked again (2026.12.28): https://www.cyberattaque.org/le-cadastre-francais-de-nouveau-pirate-bercy-confirme-un-vol-de-donnees
- Mallory, France confirms data theft at cadastral portal (2026.12.28): https://mallory.ai/stories/01a2be41-05ed-7bf8-98d3-af54bf755e28

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
