# [Incident Record] Ivanti EPMM zero-days CVE-2026-1281 and 1340 (multiple countries)

> Summary: Two critical vulnerabilities in a mobile device management (MDM) server, exploited in the wild.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0129-IVANTI-EPMM |
| Target | Ivanti EPMM zero-days CVE-2026-1281 and 1340 (multiple countries) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.29 |
| Type | Mass-exploited vulnerability |
| Damage | Risk of mobile device management server takeover (affected organizations undisclosed) |
| Cause | Two critical EPMM vulnerabilities exploited in the wild |
| Impact Scale | Small |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On January 29, Ivanti disclosed two critical vulnerabilities (CVE-2026-1281 and CVE-2026-1340) in its mobile device management (MDM) product EPMM, and exploitation in the wild was confirmed [Reported].

## 2. Attack Techniques

- CERT-EU summarized that two critical EPMM vulnerabilities, including CVE-2026-1281, were used in real attacks. [Reported] ([CERT-EU, Cyber Brief 26-02 (January 2026 threat summary) (2026)](https://cert.europa.eu/publications/threat-intelligence/cb26-02/markdown))
- Affected organizations and the attackers were not disclosed at the time of the announcement. [Reported] ([CERT-EU, Cyber Brief 26-02 (January 2026 threat summary) (2026)](https://cert.europa.eu/publications/threat-intelligence/cb26-02/markdown))
- Where we looked: CERT-EU Cyber Brief 26-02, Ivanti security advisory (could not connect). The detailed vulnerability type and the actual intrusion method could not be confirmed for this record.

## 3. Prevention Checkpoints

- **MDM server exposure:** Open EPMM admin and API ports to the internet minimally and apply patches immediately.
- **Checking for compromise:** Review web logs and newly created files and accounts for the exposure period before patching.

## References

- CERT-EU, Cyber Brief 26-02 (January 2026 threat summary) (2026): https://cert.europa.eu/publications/threat-intelligence/cb26-02/markdown

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
