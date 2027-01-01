# [Incident Record] THORChain (decentralized cross-chain trading protocol, Switzerland)

> Summary: About USD 10.7 million drained after one vault was compromised, trading halted. Cause undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0515-THORCHAIN |
| Target | THORChain (decentralized cross-chain trading protocol, Switzerland) |
| Category | Overseas |
| Occurred | 5.15 |
| Disclosed | 5.15 |
| Type | Crypto asset theft |
| Damage | About USD 10.7 million of protocol assets stolen, trading halted |
| Cause | One of six vaults compromised, cause undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Decentralized cross-chain trading protocol THORChain said on May 15 that one vault was breached and it halted trading [Official]. It said the loss was about USD 10.7 million and limited to protocol-owned assets [Official].

## 2. Attack Techniques

- THORChain said a vault was compromised and trading was halted, that user funds are safe, and that only protocol-owned funds were affected. [Official] ([The Record, More than $10 million stolen from crypto platform THORChain (2026.05)](https://therecord.media/more-than-10-million-stolen-crypto-platform-thorchain))
- It said the network automatically detected the anomalous behavior and halted signing activity. [Official] ([The Record, More than $10 million stolen from crypto platform THORChain (2026.05)](https://therecord.media/more-than-10-million-stolen-crypto-platform-thorchain))
- Early analysts estimated that more than 36 bitcoin (about USD 3 million) and about USD 7 million in other coins were drained. [Reported] ([The Record, More than $10 million stolen from crypto platform THORChain (2026.05)](https://therecord.media/more-than-10-million-stolen-crypto-platform-thorchain))
- One of six vaults was breached, and protocol assets across multiple blockchains were affected. [Reported] ([Check Point Research, Threat Intelligence News (May 18, 2026) (2026.05)](https://research.checkpoint.com/wp-content/uploads/2026/05/Threat_Intelligence_News_2026-05-18.pdf))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: The Record, Check Point Research weekly threat intelligence (5.18).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking vault signing keys and signing node operating privileges.
- **Automatic halt:** The mechanism that automatically halts signing when anomalous withdrawals are detected reduced the damage. Set withdrawal limits and halt conditions in advance.

## References

- The Record, More than $10 million stolen from crypto platform THORChain (2026.05.15): https://therecord.media/more-than-10-million-stolen-crypto-platform-thorchain
- Check Point Research, Threat Intelligence News (May 18, 2026) (2026.05.18): https://research.checkpoint.com/wp-content/uploads/2026/05/Threat_Intelligence_News_2026-05-18.pdf

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
