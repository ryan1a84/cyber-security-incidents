# [Incident Record] Xacte (medical billing platform for doctors, Quebec, Canada)

> Summary: Billing platform for 9,000+ doctors down, payments delayed. Access suspended after cyber incident, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-XACTE |
| Target | Xacte (medical billing platform for doctors, Quebec, Canada) |
| Category | Overseas |
| Occurred | 12.15 |
| Disclosed | 12.22 |
| Type | Service outage |
| Damage | Billing platform for 9,000+ doctors down, payments delayed |
| Cause | Access suspended after cyber incident, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Xacte, a billing platform used by more than 9,000 Quebec doctors, was hit by a cyberattack on December 15 and has been down for over a week. [Reported]
- Some doctors are being paid late, and the company does not expect to be back before December 29. Quebec's health insurance board RAMQ said its own systems were not compromised. [Reported]
- There are concerns about patient data such as health insurance numbers, but whether data was taken is undisclosed. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([98.5 Montréal, Cybersécurité : des médecins craignent pour les données de leurs patients (2026.12)](https://www.985fm.ca/balados/640009/episode/823797/cybersecurite-des-medecins-craignent-pour-les-donnees-de-leurs-patients))
- Where we looked: 98.5 Montréal, Montreal Gazette(Beloud), AV Resilience Consulting.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check outbound logs first to see whether health insurance numbers in billing data left the system.
- **Second billing route:** Clinics should prepare a way to bill the insurer directly when the platform is down.

## References

- 98.5 Montréal, Cybersécurité : des médecins craignent pour les données de leurs patients (2026.12.22): https://www.985fm.ca/balados/640009/episode/823797/cybersecurite-des-medecins-craignent-pour-les-donnees-de-leurs-patients
- Montreal Gazette(Beloud), Quebec medical billing website still shut down a week after cyberattack (2026.12.22): https://www.beloud.com/news/153793973
- AV Resilience Consulting, Québec medical billing platform Xacte remains unavailable after cybersecurity incident (2026.12.23): https://www.avresilienceconsulting.com/qubec-medical-billing-platform-xacte-remains-unavailable-after-cybersecurity-incident-895968

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
