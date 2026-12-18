# [Incident Record] AsyncAPI npm Packages (Open Source, Multiple Countries)

> Summary: Malware in 5 versions of AsyncAPI npm packages. A CI workflow configuration flaw let the official release pipeline publish malicious versions.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0715-ASYNCAPI-NPM |
| Target | AsyncAPI npm Packages (Open Source, Multiple Countries) |
| Category | Overseas |
| Occurred | 7.14 |
| Disclosed | 7.15 |
| Type | Supply chain |
| Damage | Malware planted in and distributed with 5 npm package versions |
| Cause | Abuse of a GitHub Actions pull_request_target workflow |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Five versions of npm packages of API specification tool AsyncAPI (@asyncapi/generator, @asyncapi/specs, etc.) were published containing the malicious framework Miasma [Reported].
- Rather than tokens being stolen, the official release workflow published the malicious versions. As a result, even SLSA provenance attestations were attached as valid.
- This workflow flaw was reported with a PoC in April, but the fix PR remained unmerged.

## 2. Attack Techniques

- The pull_request_target workflow in the asyncapi/generator repository checked out PR-side code and ran it with secret permissions (a so-called pwn request). [Reported] ([The Hacker News, Compromised AsyncAPI npm packages (2026.07)](https://thehackernews.com/2026/07/compromised-asyncapi-npm-packages.html))
- The attacker gained push access to the repository, pushed a commit, and had the official release workflow publish the packages. There was no npm token theft or admin account takeover. [Reported] ([The Hacker News, Compromised AsyncAPI npm packages (2026.07)](https://thehackernews.com/2026/07/compromised-asyncapi-npm-packages.html))
- It runs at require() time without an install script, fetches a second-stage loader from IPFS, and launches Miasma. There are 6 C2 channels (HTTP, Nostr, IPFS, Ethereum contracts, etc.). [Reported] ([The Hacker News, Compromised AsyncAPI npm packages (2026.07)](https://thehackernews.com/2026/07/compromised-asyncapi-npm-packages.html))
- This flaw was reported with a PoC (PR #2078) in April, but the fix PR was not merged until July 14. [Reported] ([The Hacker News, Compromised AsyncAPI npm packages (2026.07)](https://thehackernews.com/2026/07/compromised-asyncapi-npm-packages.html))
- The 5 malicious versions were removed from npm. Build and development environments that loaded the modules should be considered compromised. [Reported] ([WiseGuru, Weekly Review 2026-07-20 (2026.07)](https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/))

## 3. Prevention Checkpoints

- **CI workflows:** Find and remove workflows that check out PR code under pull_request_target, and separate secret permissions.
- **Dependency intake:** Do not use new versions immediately but delay intake by a few days, and block and monitor external communication (IPFS, etc.) from build servers.
- **Report handling:** Track CI vulnerabilities received through external security reports to merge with a set deadline.

## References

- The Hacker News, AsyncAPI npm package compromise (2026.7.15): https://thehackernews.com/2026/07/compromised-asyncapi-npm-packages.html
- WiseGuru, Weekly Review 2026-07-20 (2026.7.20): https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
