# [Incident Record] Distribution of Backdoored Installers via TrueConf Server Vulnerability (Head Mare, Russia)

> Summary: Unpatched TrueConf video conferencing servers breached and client installers swapped for backdoored versions.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0808-TRUECONF-HEADMARE |
| Target | Distribution of backdoored installers via TrueConf server vulnerability (Head Mare, Russia) |
| Category | Overseas |
| Occurred | 2026.7 |
| Disclosed | 8.7 |
| Type | Supply chain |
| Damage | Backdoored installers distributed to many Russian organizations |
| Cause | Exploitation of a sandbox escape vulnerability in unpatched TrueConf servers |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- TrueConf is an on-premises video conferencing product used by Russian companies and government instead of Zoom or Teams [Reported].
- In July, Kaspersky found an attack in which the hacking group Head Mare breached customers' TrueConf servers and swapped client installers, and disclosed it on August 7 [Reported].
- Instrumentation, electronics, transportation, energy, IT and software development companies were targeted, and employees of other companies who connected to a partner's server could also be infected [Reported].

## 2. Attack Techniques

- A flaw allowing unauthenticated script execution in TrueConf's isolated environment (CVE-2026-72529, KLCERT-26-057) and a flaw allowing sandbox escape to run OS commands (CVE-2026-72530, KLCERT-26-058) were used. They were fixed in 5.3.9, 5.4.9 and 5.5.5 on June 18, but unpatched servers were hit. [Reported] ([Kaspersky ICS CERT, TrueConf Server missing authentication for critical function (2026.8.7)](https://ics-cert.kaspersky.com/advisories/2026/08/11/trueconf-server-missing-authentication-for-critical-function/), [Kaspersky ICS CERT, TrueConf Server breakout from isolated environment (2026.8.7)](https://ics-cert.kaspersky.com/vulnerabilities/trueconf-server-breakout-from-isolated-environment/))
- The attacker accessed the TrueConf DB via a web shell, then replaced legitimate installers hosted on the server with versions containing the PhantomCore backdoor. [Reported] ([BleepingComputer, TrueConf servers breached to trojanize installers (2026.8)](https://bleepingcomputer.com/news/security/hackers-breach-trueconf-to-trojanize-client-installers-with-backdoors))
- Users received and ran installers without digital signatures as updates, and PhantomGraph, which receives commands via OneDrive, dumped LSASS memory to steal credentials. [Reported] ([BleepingComputer, TrueConf servers breached to trojanize installers (2026.8)](https://bleepingcomputer.com/news/security/hackers-breach-trueconf-to-trojanize-client-installers-with-backdoors))

## 3. Prevention Checkpoints

- **On-premises collaboration servers:** Apply security patches to video conferencing and messenger servers as soon as they are released.
- **Catching it earlier:** Periodically check hashes and signatures of client installers distributed by servers, and block execution of unsigned updates.
- **Reducing damage:** Require that installers received from partner servers also be installed only through internal distribution channels.

## References

- BleepingComputer, Hackers breach TrueConf to trojanize client installers with backdoors (2026.8.8): https://bleepingcomputer.com/news/security/hackers-breach-trueconf-to-trojanize-client-installers-with-backdoors
- Kaspersky ICS CERT, TrueConf Server missing authentication for critical function (2026.8.7): https://ics-cert.kaspersky.com/advisories/2026/08/11/trueconf-server-missing-authentication-for-critical-function/
- Kaspersky ICS CERT, TrueConf Server breakout from isolated environment (2026.8.7): https://ics-cert.kaspersky.com/vulnerabilities/trueconf-server-breakout-from-isolated-environment/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
