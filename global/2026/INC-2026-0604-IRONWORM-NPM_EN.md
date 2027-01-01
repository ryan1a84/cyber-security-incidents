# [Incident Record] IronWorm npm supply chain attack (37 packages, multiple countries)

> Summary: Rust infostealer worm distributed in 37 npm packages via a hijacked account. eBPF rootkit and Tor C2, targeting AI and cloud keys.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0604-IRONWORM-NPM |
| Target | IronWorm npm supply chain attack (37 packages, multiple countries) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.3 |
| Type | Supply chain |
| Damage | 37 npm packages infected, developer and CI credentials stolen |
| Cause | npm account hijacked, self-propagation with stolen tokens |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- IronWorm, which started from the hijacked npm account 'asteroiddao', spread to 37 packages [Reported].
- On install, a Rust binary runs, steals cloud and AI service keys from developer PCs and CI, and uses those keys to re-infect the victims' packages [Reported].
- It is a self-propagating attack that swept the npm ecosystem in June, alongside the Miasma worm (the Red Hat and Microsoft cases) in the same period [Reported].

## 2. Attack Techniques

- Infected versions executed a Rust ELF binary via `preinstall`; how the account was hijacked has not been revealed. [Reported] ([BleepingComputer, New IronWorm malware hits 36 packages in npm supply-chain attack (2026.6)](https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/))
- On June 3 JFrog disclosed that every package of the hijacked account had been republished with a malicious version and listed 37 packages in its indicators. The first press report counted 36. [Reported] ([JFrog, IronWorm: Shai-Hulud's rustier cousin (2026.6.3)](https://research.jfrog.com/post/iron-worm-shai-hulud-rustier-cousin/))
- It targets 86 environment variables and 20 types of credential files (OpenAI, AWS, Anthropic and npm keys, Vault configuration, SSH keys, Exodus wallet), hides with an eBPF kernel rootkit, and communicates over Tor. [Reported] ([BleepingComputer, New IronWorm malware hits 36 packages in npm supply-chain attack (2026.6)](https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/))
- It spreads by publishing infected versions of victims' packages using stolen npm credentials and Trusted Publishing workflow secrets. [Reported] ([BleepingComputer, New IronWorm malware hits 36 packages in npm supply-chain attack (2026.6)](https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/))
- It obscured tracing by faking the commit author as "claude" and timestamps up to 13 years in the past. [Reported] ([BleepingComputer, New IronWorm malware hits 36 packages in npm supply-chain attack (2026.6)](https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/))

## 3. Prevention Checkpoints

- **Publishing accounts:** Enforce two-factor authentication on npm publishing accounts, and publish only through protected CI workflows, not personal tokens.
- **Install scripts:** Block install scripts such as `preinstall` by default in build and development environments.
- **Minimizing key exposure:** Do not keep long-lived cloud and AI keys in CI runner or developer PC environment variables; replace them with short-lived tokens.

## References

- BleepingComputer, New IronWorm malware hits 36 packages in npm supply-chain attack (2026.6.4): https://www.bleepingcomputer.com/news/security/new-ironworm-malware-hits-36-packages-in-npm-supply-chain-attack/
- JFrog, IronWorm: Shai-Hulud's rustier cousin (2026.6.3): https://research.jfrog.com/post/iron-worm-shai-hulud-rustier-cousin/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
