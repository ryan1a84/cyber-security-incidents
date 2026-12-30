# [Incident Record] Citrix (Endpoint Management cloud CEM, US)

> Summary: Customers' managed device data, location history, certificates and keys taken; customer count undisclosed. Unpatched Apache Axis 1.4 flaw CVE-2026-90436.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-CITRIX-CEM-CLOUD |
| Target | Citrix (Endpoint Management cloud CEM, US) |
| Category | Overseas |
| Occurred | 12.24 |
| Disclosed | 12.28 |
| Type | Vulnerability exploitation |
| Damage | Customers' managed device data, location history, certificates and keys taken; customer count undisclosed |
| Cause | Unpatched Apache Axis 1.4 flaw CVE-2026-90436 |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.24: The attacker took one production server and reached customer databases, backups and service credentials. [Reported]
- 12.28: Citrix disclosed it. It treats every key stored by affected customers as exposed, even encrypted ones. [Reported]
- Self-run XenMobile Server was not part of this theft, but a patch for the same flaw was released. [Reported]

## 2. Attack Techniques

- CVE-2026-90436 allows code execution without login. It was published on 11.6 and joined CISA's exploited list on 11.18. [Reported] ([SecurityWeek, Citrix Cloud Service Hacked via Known Apache Vulnerability (2026.12.29)](https://www.securityweek.com/citrix-cloud-service-hacked-via-known-apache-vulnerability/))
- Axis 1.4 dates to 2006 and is no longer maintained. [Reported] ([CyberScoop, Citrix CEM breach and customer data theft (2026.12.29)](https://cyberscoop.com/citrix-endpoint-management-cloud-breach-cve-2026-90436-apache-axis/))
- Where we looked: SecurityWeek, CyberScoop.

## 3. Prevention Checkpoints

- **CEM customers:** Replace certificates, API keys, AD and Entra ID accounts, and VPN and Wi-Fi passwords.
- **Old components:** Look for Axis 1.x inside products. This breach came 36 days after the CISA listing.

## References

- SecurityWeek, Citrix Cloud Service Hacked via Known Apache Vulnerability (2026.12.29): https://www.securityweek.com/citrix-cloud-service-hacked-via-known-apache-vulnerability/
- CyberScoop, Citrix CEM breach and customer data theft (2026.12.29): https://cyberscoop.com/citrix-endpoint-management-cloud-breach-cve-2026-90436-apache-axis/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
