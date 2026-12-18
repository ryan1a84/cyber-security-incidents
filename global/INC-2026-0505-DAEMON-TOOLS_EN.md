# [Incident Record] DAEMON Tools installer tampering (AVB Disc Soft, multiple countries)

> Summary: Backdoor in legitimately signed installers on the official site. Thousands of infection attempts in over 100 countries.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0505-DAEMON-TOOLS |
| Target | DAEMON Tools installer tampering (AVB Disc Soft, multiple countries) |
| Category | Overseas |
| Occurred | 4.8 (tampering began) |
| Disclosed | 5.5 |
| Type | Supply chain |
| Damage | Backdoor in legitimately signed installers, infection attempts in over 100 countries |
| Cause | Installers on the official distribution site tampered with |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Kaspersky's analysis on May 5 revealed that official installers of the disk virtualization tool DAEMON Tools had been distributed in tampered form since April 8 [Reported]. It is a supply chain incident in which users in over 100 countries received infection attempts through a single software vendor [Inferred].

## 2. Attack Techniques

- Installers for versions 12.5.0.2421 to 12.5.0.2434 were distributed from the official site bearing the legitimate developer's signature. [Reported] ([Securelist (Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))
- The tampered binary runs at startup, connects to a typosquatted C2 domain and executes shell commands received in the response. [Reported] ([Securelist (Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))
- Thousands of infection attempts came from more than 100 countries, and about 10% were on corporate or institutional PCs. [Reported] ([Securelist (Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))
- An additional backdoor was selectively delivered only to around 10 machines at government, science, manufacturing and retail organizations. [Reported] ([Securelist (Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))
- Chinese-language traces were found, but the activity was not attributed to a specific group. [Reported] ([Securelist (Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))
- How the build and distribution environment was breached has not been disclosed. [Inferred] ([Securelist (Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))

## 3. Prevention Checkpoints

- **Bringing in external software:** Do not rely on signatures alone; verify the hash and behavior of new version installers in an isolated environment.
- **Outbound control:** Detect connections from work PCs to never-before-seen domains.
- **If you are the distributor:** Separate build servers from code signing keys and publish release hashes separately.

## References

- Securelist (Kaspersky), DAEMON Tools backdoor (2026.05.05): https://securelist.com/tr/daemon-tools-backdoor/119654/
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
