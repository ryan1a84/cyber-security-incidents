# [Incident Record] Belgian State Security Service VSSE (Belgium)

> Summary: Agents' names, phone numbers and emails leaked. Reported exploitation of a vulnerability in work phone management software (Ivanti EPMM).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0619-BELGIUM-VSSE |
| Target | Belgian State Security Service VSSE (Belgium) |
| Category | Overseas |
| Occurred | 2025.5 |
| Disclosed | 6.19 |
| Type | Data leak |
| Damage | Agents' names, phone numbers and emails leaked |
| Cause | Reported exploitation of a vulnerability in work phone management software (Ivanti EPMM) |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Information related to the work phones of agents of Belgian civilian intelligence agency VSSE leaked for nearly a year [Reported].
- It was reported that classified information was safe because it does not travel over the regular phone network. VSSE did not comment [Reported].
- The mobile device management (MDM) server became a channel for mapping the intelligence agency's organization chart [Inferred].

## 2. Attack Techniques

- It became known through an RTBF report on June 19; the attack continued from May 2025 to spring 2026. [Reported] ([Brussels Times, GSM data from State Security agents hacked (2026.6)](https://www.brusselstimes.com/2200967/gsm-data-from-state-security-agents-hacked))
- The attacker breached the software of an external vendor responsible for securing agents' work phones. [Reported] ([Brussels Times, GSM data from State Security agents hacked (2026.6)](https://www.brusselstimes.com/2200967/gsm-data-from-state-security-agents-hacked))
- The software is Ivanti EPMM, which VSSE uses to manage work phones and access rights; the vulnerability was later patched. [Reported] ([Techzine, Belgian State Security hit by Ivanti data breach (2026.6)](https://www.techzine.eu/news/security/142341/belgian-state-security-hit-by-ivanti-data-breach/))
- Agents' names, phone numbers and emails and the contact details of people they called may have been taken; classified systems were not accessed. [Reported] ([Techzine, Belgian State Security hit by Ivanti data breach (2026.6)](https://www.techzine.eu/news/security/142341/belgian-state-security-hit-by-ivanti-data-breach/))
- Some security vendors link it to China-nexus UNC5221, but there is no official attribution. It was reported as part of the same wave as the Ivanti EPMM campaign targeting the European Commission and Dutch agencies. [Reported] ([Techzine, Belgian State Security hit by Ivanti data breach (2026.6)](https://www.techzine.eu/news/security/142341/belgian-state-security-hit-by-ivanti-data-breach/))

## 3. Prevention Checkpoints

- **MDM server:** Reduce internet exposure of mobile management servers such as Ivanti EPMM and apply emergency patches immediately. (based on inferred path)
- **Long dwell time:** Since it lasted nearly a year, regularly hunt for MDM server API call history and web shell traces.
- **Device information:** Reduce the retention scope of location (GPS) and device IDs accumulated in MDM.

## References

- Brussels Times, GSM data from State Security agents hacked (2026.6.19): https://www.brusselstimes.com/2200967/gsm-data-from-state-security-agents-hacked
- Techzine, Belgian State Security hit by Ivanti data breach (2026.6.22): https://www.techzine.eu/news/security/142341/belgian-state-security-hit-by-ivanti-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
