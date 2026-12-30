# [Incident Record] GC MediAI (GC메디아이) (Misomall store for clinics)

> Summary: Clinic members' contacts, license numbers, orders and encrypted account numbers; scale undisclosed. Malware installed after intrusion; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1227-GC-MEDIAI-MISOMALL |
| Target | GC MediAI (GC메디아이) (Misomall store for clinics) |
| Category | Domestic |
| Occurred | 12.23 |
| Disclosed | 12.27 |
| Type | Malware infection |
| Damage | Clinic members' contacts, license numbers, orders and encrypted account numbers; scale undisclosed |
| Cause | Malware installed after intrusion; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.23 to 12.24: The attacker installed malware and queried the member and order database. [Reported]
- 12.27: Members were told by email. There are about 30,000 member businesses as of August; the damage scale is undisclosed. [Reported]
- Clinic names, business numbers, medical institution codes, inquiries and EMR system details are included. [Reported]
- The company also supplies the clinic EMR Uisarang. No EMR breach is reported. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Hankyung, string of hacks on medical platforms (2026.12.29)](https://www.hankyung.com/article/202612286992i))
- Where we looked: Hankyung. The company notice page could not be read.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check that store servers are separate from EMR and remote support servers.
- **Clinics:** Change EMR and tax invoice accounts that reuse the Misomall password.

## References

- Hankyung, string of hacks on medical platforms (2026.12.29): https://www.hankyung.com/article/202612286992i

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
