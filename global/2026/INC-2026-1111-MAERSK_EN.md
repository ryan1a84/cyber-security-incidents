# [Incident Record] Maersk (legacy system of an acquired company) (Denmark)

> Summary: Data exfiltrated from a legacy system (announced as containing no sensitive data). Breach of a local legacy system inherited from a previously acquired company.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1111-MAERSK |
| Target | Maersk (legacy system of an acquired company) (Denmark) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.11 |
| Type | Data leak |
| Damage | Data exfiltrated from a legacy system (announced as containing no sensitive data) |
| Cause | Breach of a local legacy system inherited from a previously acquired company |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Shipping company Maersk said it confirmed unauthorized access and data exfiltration at one local legacy system inherited from a past acquisition [Official].
- It said sensitive data does not appear to have been leaked and there was no disruption to customer operations [Official]. Reports say it is an LF Logistics system.

## 2. Attack Techniques

- The company disclosed only the unauthorized access and data extraction, not the access method. [Official] ([Maersk, IT security incident (2026.11)](https://www.maersk.com/news/articles/2026/11/11/it-security-incident))
- We assess that a legacy system not integrated after the acquisition was left outside management. [Inferred]
- The intrusion method and vulnerability type are undisclosed. Where we looked: Maersk notice, security media search. [Official] ([Maersk, IT security incident (2026.11)](https://www.maersk.com/news/articles/2026/11/11/it-security-incident))

## 3. Prevention Checkpoints

- **Acquired assets:** Put acquired companies' systems on the asset inventory and block external exposure until integration. (based on inferred path)
- **Decommissioning schedule:** Set a schedule to shut down unused legacy systems after data migration.

## References

- Maersk, IT security incident (2026.11.11): https://www.maersk.com/news/articles/2026/11/11/it-security-incident

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
