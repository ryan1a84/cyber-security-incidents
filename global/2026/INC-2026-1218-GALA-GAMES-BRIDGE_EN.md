# [Incident Record] Gala Games (blockchain gaming platform, USA)

> Summary: 188B GALA minted, about $4.5M stolen. Bridge owner or signing key leak suspected, cause undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-GALA-GAMES-BRIDGE |
| Target | Gala Games (blockchain gaming platform, USA) |
| Category | Overseas Game Company |
| Occurred | 12.18 |
| Disclosed | 12.18 |
| Type | Crypto asset theft |
| Damage | 188B GALA minted, about $4.5M stolen |
| Cause | Bridge owner or signing key leak suspected, cause undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The Solana and Ethereum bridges of Gala Games were attacked on December 18. Nearly 188 billion GALA was minted and other tokens were drained, for an estimated $4.5 million. [Reported]
- Nearly all proceeds went into Tornado Cash within three hours and GALA fell more than 22% at one point. The company had not commented at the time of the report. [Reported]

## 2. Attack Techniques

- Nine minutes after the Ethereum bridge was paused, the same owner key restarted it and 31 withdrawals with valid signatures were processed. [Reported] ([The Block, Gala Games hacker nets $4.5 million in exploit that researcher links to recent Fusionist attack (2026.12)](https://www.theblock.co/news/defi/2026-12-19-gala-games-hacker-nets-4-5-million-in-exploit-that-researcher-links-to-recent-fusionist-attack-456215))
- An on-chain researcher suspects the deployer key was compromised and sees a link to the November Fusionist bridge attack, but this is unverified. [Inferred] ([The Block, Gala Games hacker nets $4.5 million in exploit that researcher links to recent Fusionist attack (2026.12)](https://www.theblock.co/news/defi/2026-12-19-gala-games-hacker-nets-4-5-million-in-exploit-that-researcher-links-to-recent-fusionist-attack-456215))
- Where we looked: The Block, SlowMist incident list.

## 3. Prevention Checkpoints

- **Separate pause and unpause:** Use different keys for pausing and restarting a bridge so one leaked key cannot turn it back on. (based on inferred path)
- **Multisig and time locks:** Apply multisig and time delays to minting and large withdrawals.

## References

- The Block, Gala Games hacker nets $4.5 million in exploit that researcher links to recent Fusionist attack (2026.12.19): https://www.theblock.co/news/defi/2026-12-19-gala-games-hacker-nets-4-5-million-in-exploit-that-researcher-links-to-recent-fusionist-attack-456215

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
