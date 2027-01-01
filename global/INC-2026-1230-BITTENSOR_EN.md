# [Incident Record] Bittensor (decentralized AI network, TAO, multiple countries)

> Summary: About 229,000 TAO moved from five accounts (about $37 million); chain paused. Proof verification flaw in RISC Zero used for wallet migration; the 12.15 patch was not applied.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1230-BITTENSOR |
| Target | Bittensor (decentralized AI network, TAO, multiple countries) |
| Category | Overseas |
| Occurred | 12.30 |
| Disclosed | 12.30 |
| Type | Crypto asset theft |
| Damage | About 229,000 TAO moved from five accounts (about $37 million); chain paused |
| Cause | Proof verification flaw in RISC Zero used for wallet migration; the 12.15 patch was not applied |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.10: A feature for moving wallets to post-quantum keys was added. [Reported]
- 12.30: The attacker bound a key to six accounts and drained five. About 159,000 TAO left through bridges. [Reported]
- 12.30 06:22 UTC: The chain was paused, resuming at 17:32. About 91,000 TAO was recovered. [Reported]
- Chainalysis linked the funds to the 12.21 SynFutures exploit. [Reported]

## 2. Attack Techniques

- RISC Zero 3.1.0 and earlier could accept proofs of false statements. The vendor fixed it in 3.2.0 on 12.15. There is no CVE; the advisory is GHSA-2hwm-f3w3-mqh4. [Official] ([RISC Zero, GHSA-2hwm-f3w3-mqh4 (2026.12.15)](https://github.com/risc0/risc0/security/advisories/GHSA-2hwm-f3w3-mqh4))
- Bittensor had copied and modified the code, and so missed the update. [Reported] ([crypto.news, Bittensor hack exposes missed patch (2026.12.31)](https://crypto.news/bittensor-hack-risc-zero-missed-security-patch/))
- Forged ownership proofs tied the attacker's key to existing accounts. [Reported] ([crypto.news, Bittensor hack exposes missed patch (2026.12.31)](https://crypto.news/bittensor-hack-risc-zero-missed-security-patch/))
- Where we looked: crypto.news, Cryptonomist, the RISC Zero advisory, an on-chain verification on GitHub.

## 3. Prevention Checkpoints

- **Copied code:** If you vendor a library into your repo, subscribe to its advisories and assign an owner.
- **Missed advisories:** Some advisories never reach Dependabot, so check key libraries' advisory pages directly.
- **New features:** Launch features that change asset ownership with transfer caps and a delay.

## References

- crypto.news, Bittensor hack exposes missed patch (2026.12.31): https://crypto.news/bittensor-hack-risc-zero-missed-security-patch/
- Cryptonomist, Arisk links Bittensor exploit funds (2026.12.31): https://en.cryptonomist.ch/2026/12/31/bittensor-exploit/
- RISC Zero, GHSA-2hwm-f3w3-mqh4 (2026.12.15): https://github.com/risc0/risc0/security/advisories/GHSA-2hwm-f3w3-mqh4
- V. Stetsenko, on-chain verification of the Bittensor incident (2026.12.31): https://github.com/VolodymyrStetsenko/bittensor-2026-12-30-incident-verification

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
