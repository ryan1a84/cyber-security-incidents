# [Incident Record] NSW Rural Fire Service (NSW RFS) (Australia)

> Summary: Remote access system breached with a stolen account, some files exfiltrated. Nova ransomware group claims 200GB.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0617-NSW-RFS |
| Target | NSW Rural Fire Service (NSW RFS) (Australia) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.17 |
| Type | Data leak |
| Damage | Some internal files exfiltrated, operational passwords reset |
| Cause | Login to remote access system with a stolen account |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Russian-speaking ransomware group Nova claimed in mid-June to have taken 200GB of data from the NSW government network, and on June 17 the state government began responding [Reported].
- It initially said there was "no evidence of access to sensitive information", but on June 29 the RFS officially confirmed unauthorized access and informed its members [Official].
- Encryption did not succeed, but some files appear to have been exfiltrated; it said firefighting operations were not affected [Reported].

## 2. Attack Techniques

- The RFS said "the incident began with a compromised account and involved a remote access system". [Official] ([Information Age, NSW Rural Fire Service admits security incident (2026.6)](https://ia.acs.org.au/article/2026/nsw-rural-fire-service-admits-security-incident.html))
- The attacker claimed to have stolen data through the remote access solution Citrix. [Claimed] ([Information Age, NSW Rural Fire Service admits security incident (2026.6)](https://ia.acs.org.au/article/2026/nsw-rural-fire-service-admits-security-incident.html))
- It was reported that an outside company supporting radio/communications infrastructure may have been involved. [Reported] ([Information Age, NSW Rural Fire Service admits security incident (2026.6)](https://ia.acs.org.au/article/2026/nsw-rural-fire-service-admits-security-incident.html))
- After the incident it changed operational passwords, such as the Bureau of Meteorology service account, and blocked access to some websites. [Reported] ([Information Age, NSW Rural Fire Service admits security incident (2026.6)](https://ia.acs.org.au/article/2026/nsw-rural-fire-service-admits-security-incident.html))

## 3. Prevention Checkpoints

- **Remote access accounts:** Apply phishing-resistant two-step authentication to all accounts for remote access such as Citrix, and open outside company accounts only when needed.
- **Anomalous login detection:** Alert on logins from new devices, new countries or outside business hours at the remote access gateway.
- **Public response:** Right after an attacker's claim, do not assert "no sensitive information"; announce only the confirmed scope.

## References

- Information Age, NSW Rural Fire Service admits security incident (2026.6.29): https://ia.acs.org.au/article/2026/nsw-rural-fire-service-admits-security-incident.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
