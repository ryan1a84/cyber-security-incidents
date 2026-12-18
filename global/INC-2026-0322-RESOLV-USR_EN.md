# [Incident Record] Resolv Labs (USR stablecoin, global)

> Summary: The private key approving minting was stolen, and USD 80 million worth of unbacked stablecoin was minted.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0322-RESOLV-USR |
| Target | Resolv Labs (USR stablecoin, global) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.22 |
| Type | Crypto asset theft |
| Damage | About USD 80 million of unbacked USR minted, about USD 24.5 million in ETH withdrawn |
| Cause | Minting approved with a stolen private key; no mint cap validation |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- DeFi platform Resolv's stablecoin USR lost its peg due to unauthorized minting and fell to about 26 cents [Reported].
- Resolv said there was unauthorized access to its infrastructure with a "compromised private key" and temporarily paused its app [Official].

## 2. Attack Techniques

- The attacker deposited USD 100,000–200,000 in USDC and used the USR minting function to create about USD 80 million worth of unbacked USR. [Reported] ([The Record, USD 24.5 million stolen from Resolv DeFi platform (2026.3)](https://therecord.media/hacker-breaches-resolv-defi-25-million?web_view=true))
- Chainalysis analyzed that the private key of a separate service approving mint amounts had been stolen and that the system did not enforce a mint cap. [Reported] ([The Record, USD 24.5 million stolen from Resolv DeFi platform (2026.3)](https://therecord.media/hacker-breaches-resolv-defi-25-million?web_view=true))
- The attacker swapped the USR for about 11,408 ETH (about USD 24.5 million). [Reported] ([The Record, USD 24.5 million stolen from Resolv DeFi platform (2026.3)](https://therecord.media/hacker-breaches-resolv-defi-25-million?web_view=true))
- Resolv offered 10% if the rest was returned and announced exchange freezes and legal action. [Official] ([The Record, USD 24.5 million stolen from Resolv DeFi platform (2026.3)](https://therecord.media/hacker-breaches-resolv-defi-25-million?web_view=true))

## 3. Prevention Checkpoints

- **Mint approval key:** Store mint approval keys in an HSM with multi-signature so a single key cannot approve.
- **Cap validation:** Enforce a collateral-based mint cap on the contract side so that even if a key is stolen, unlimited minting is impossible.
- **Blocking abnormal minting:** Put in a circuit breaker that automatically halts unusually large mints and bulk swaps.

## References

- The Record, USD 24.5 million stolen from Resolv DeFi platform (2026.3.24): https://therecord.media/hacker-breaches-resolv-defi-25-million?web_view=true

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
