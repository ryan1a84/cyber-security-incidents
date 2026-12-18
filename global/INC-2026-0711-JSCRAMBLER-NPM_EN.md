# [Incident Record] Jscrambler npm package (package distributed by a security vendor, multiple countries)

> Summary: npm publishing credentials of a JS protection vendor were stolen and an infostealer malicious version was published. Downloaded 1,479 times in 2 hours.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0711-JSCRAMBLER-NPM |
| Target | Jscrambler npm package (package distributed by a security vendor, multiple countries) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.11 |
| Type | Supply chain |
| Damage | Malicious version published for 2 hours, 1,479 downloads |
| Cause | Theft of npm publishing credentials |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- JavaScript protection vendor Jscrambler announced on Saturday, July 11 that malicious versions of its npm package had been published without authorization [Official].
- The malicious versions were public for about 2 hours and downloaded 1,479 times. The legitimate package has about 17,000 weekly downloads.
- Because keys and credentials may have been stolen from development environments that downloaded it, the impact scale was classified as Large (malware on user PCs).

## 2. Attack Techniques

- The company said the malicious versions were uploaded because "npm publishing credentials were stolen", and revoked those credentials. [Official] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))
- The malicious versions were 8.14, 8.16, 8.17 and 8.20; the safe version is 8.22. Four Jscrambler packages depending on this package were also replaced. [Reported] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))
- The malware ran in a preinstall hook and targeted source code, development and cloud credentials, AI coding tool settings, crypto wallets, and browser and messenger data. [Reported] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))
- Socket's analysis found every string was obfuscated with ChaCha20-Poly1305. [Reported] ([BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.07)](https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware))

## 3. Prevention Checkpoints

- **Publishing credentials:** Tie npm publishing to trusted publishing and two-factor authentication instead of long-lived tokens.
- **Install scripts:** Block execution of install scripts such as preinstall by default when installing dependencies in build environments.
- **Reducing damage:** Treat environments that received a malicious version as compromised and rotate all keys.

## References

- BleepingComputer, Hackers backdoor Jscrambler npm package with infostealer malware (2026.7.13): https://bleepingcomputer.com/news/security/hackers-backdoor-jscrambler-npm-package-with-infostealer-malware
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
