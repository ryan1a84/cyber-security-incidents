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
| Cause | Critical EPMM flaw CVE-2026-1281 exploited as a zero-day (1340 added to KEV in April) |
| Impact Scale | Small |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- On January 29, Ivanti disclosed two critical vulnerabilities (CVE-2026-1281 and CVE-2026-1340) in its mobile device management (MDM) product EPMM, and exploitation in the wild was confirmed [Reported].

## 2. Attack Techniques

- CERT-EU summarized that two critical EPMM vulnerabilities, including CVE-2026-1281, were used in real attacks. [Reported] ([CERT-EU, Cyber Brief 26-02 (January 2026 threat summary) (2026)](https://cert.europa.eu/publications/threat-intelligence/cb26-02/markdown))
- At disclosure, only CVE-2026-1281 was confirmed as exploited as a zero-day. Whether CVE-2026-1340 had been exploited was unclear at the time, and CISA added it to KEV only on April 8. [Reported] ([Rapid7, Critical Ivanti EPMM zero-day exploited in the wild (2026.1.30)](https://rapid7.com/blog/post/etr-critical-ivanti-endpoint-manager-mobile-epmm-zero-day-exploited-in-the-wild-eitw-cve-2026-1281-1340), [Cybersecurity Dive, CISA adds second critical flaw in Ivanti EPMM to KEV (2026.4)](https://cybersecuritydive.com/news/cisa-second-critical-flaw-ivanti-epmm-exploited/817080))
- Affected organizations and the attackers were not disclosed at the time of the announcement. [Reported] ([CERT-EU, Cyber Brief 26-02 (January 2026 threat summary) (2026)](https://cert.europa.eu/publications/threat-intelligence/cb26-02/markdown))
- Where we looked: CERT-EU Cyber Brief 26-02, Ivanti security advisory (could not connect). The detailed vulnerability type and the actual intrusion method could not be confirmed for this record.

## 3. Prevention Checkpoints

- **MDM server exposure:** Open EPMM admin and API ports to the internet minimally and apply patches immediately.
- **Checking for compromise:** Review web logs and newly created files and accounts for the exposure period before patching.

## References

- CERT-EU, Cyber Brief 26-02 (January 2026 threat summary) (2026): https://cert.europa.eu/publications/threat-intelligence/cb26-02/markdown
- Rapid7, Critical Ivanti EPMM zero-day exploited in the wild (2026.1.30): https://rapid7.com/blog/post/etr-critical-ivanti-endpoint-manager-mobile-epmm-zero-day-exploited-in-the-wild-eitw-cve-2026-1281-1340
- Cybersecurity Dive, CISA adds second critical flaw in Ivanti EPMM to KEV (2026.4): https://cybersecuritydive.com/news/cisa-second-critical-flaw-ivanti-epmm-exploited/817080

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
