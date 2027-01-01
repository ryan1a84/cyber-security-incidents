# [Incident Record] Partnered Health (Australia)

> Summary: Patient data accessed through a breach of part of an Australian primary care chain's network. Posted by INC Ransom; court injunction obtained.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0716-PARTNERED-HEALTH |
| Target | Partnered Health (Australia) |
| Category | Overseas |
| Occurred | 6.23 |
| Disclosed | 7.16 |
| Type | Ransomware |
| Damage | Patient personal data at multiple clinics accessed, 11 files published |
| Cause | Breach of part of the network (INC Ransom claim), path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Australia's Partnered Health, which runs more than 60 clinics, first disclosed on July 16 an attack from June 23 [Official].
- More affected patients were subsequently identified and are being notified directly, and it obtained a court injunction preventing access to the stolen data.

## 2. Attack Techniques

- The company said the incident affected "part of the network" and did not disclose the intrusion method. [Official] ([Cyber Daily, Partnered Health responds to INC Ransom data breach claims (2026.08)](https://www.cyberdaily.au/security/13986-exclusive-partnered-health-responds-to-inc-ransom-data-breach-claims))
- The attacker posted online 11 files said to contain personal data, and the company is verifying their authenticity and contents. [Official] ([Cyber Daily, Partnered Health responds to INC Ransom data breach claims (2026.08)](https://www.cyberdaily.au/security/13986-exclusive-partnered-health-responds-to-inc-ransom-data-breach-claims))
- INC Ransom listed the company on its leak site on July 30. It was reported that at least 21 clinics may have been exposed. [Claimed] ([Cyber Daily, Partnered Health responds to INC Ransom data breach claims (2026.08)](https://www.cyberdaily.au/security/13986-exclusive-partnered-health-responds-to-inc-ransom-data-breach-claims))
- Where we looked: Cyber Daily, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the remote access paths and shared accounts connecting clinics and headquarters.
- **Clinic separation:** Divide access scope so that a breach at one clinic does not spread to other clinics' patient data.

## References

- Cyber Daily, Partnered Health responds to INC Ransom data breach claims (2026.8.3): https://www.cyberdaily.au/security/13986-exclusive-partnered-health-responds-to-inc-ransom-data-breach-claims
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
