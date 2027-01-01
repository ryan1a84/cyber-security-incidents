# [Incident Record] Jscrambler npm package (package distributed by a security vendor, multiple countries)

> Summary: npm publishing token stolen after a developer's machine was compromised; five infostealer versions published. Downloaded 1,614 times including dependent packages.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0711-JSCRAMBLER-NPM |
| Target | Jscrambler npm package (package distributed by a security vendor, multiple countries) |
| Category | Overseas |
| Occurred | 7.11 |
| Disclosed | 7.11 |
| Type | Supply chain |
| Damage | Five malicious versions published; 1,614 downloads including dependent packages |
| Cause | npm publishing token stolen after a developer's machine was compromised |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- JavaScript protection vendor Jscrambler announced on Saturday, July 11 that malicious versions of its npm package had been published without authorization [Official].
- Early reports said the malicious versions were downloaded 1,479 times in about 2 hours; the company's July 16 postmortem counted 1,614 across all affected packages [Official]. The legitimate package has about 17,000 weekly downloads [Reported].
- Because keys and credentials may have been stolen from development environments that downloaded it, the impact scale was classified as Large (malware on user PCs).

## 2. Attack Techniques

- A developer's machine was compromised, exposing a GitHub SSH key and npm publishing credentials. The attacker entered the repository, used a GitHub Actions workflow to steal the npm publishing token, and published malicious versions directly to npm. [Official] ([Jscrambler, Security Incident Postmortem: Malicious Versions of the jscrambler npm Package (2026.7.16)](https://jscrambler.com/blog/security-incident-postmortem-jscrambler/))
- There were five malicious versions: 8.14.0, 8.16.0, 8.17.0, 8.18.0 and 8.20.0; the safe version is 8.22.0. 8.18.0 was only identified as malicious on July 13, and four Jscrambler packages pinned to it were also replaced. [Official] ([Jscrambler, Security Incident Postmortem: Malicious Versions of the jscrambler npm Package (2026.7.16)](https://jscrambler.com/blog/security-incident-postmortem-jscrambler/))
- The malware ran in a preinstall hook and targeted source code, development and cloud credentials, AI coding tool settings, crypto wallets, and browser and messenger data. [Reported] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))
- Socket's analysis found every string was obfuscated with ChaCha20-Poly1305. [Reported] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))

## 3. Prevention Checkpoints

- **Publishing credentials:** Tie npm publishing to trusted publishing and two-factor authentication instead of long-lived tokens.
- **Install scripts:** Block execution of install scripts such as preinstall by default when installing dependencies in build environments.
- **Reducing damage:** Treat environments that received a malicious version as compromised and rotate all keys.

## References

- BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.7.13): https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026
- Jscrambler, Security Incident Postmortem: Malicious Versions of the jscrambler npm Package (2026.7.16): https://jscrambler.com/blog/security-incident-postmortem-jscrambler/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
