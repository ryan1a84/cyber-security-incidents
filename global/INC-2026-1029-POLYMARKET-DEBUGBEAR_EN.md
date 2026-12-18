# [Incident Record] Polymarket (prediction market, via third-party script DebugBear, US)

> Summary: A third-party performance monitoring script embedded in the site was tampered with to sell logged-in users' positions and drain tokens. About USD 2.57 million traced.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1029-POLYMARKET-DEBUGBEAR |
| Target | Polymarket (prediction market, via third-party script DebugBear, US) |
| Category | Overseas |
| Occurred | 10.29 |
| Disclosed | 10.29 |
| Type | Supply chain |
| Damage | About USD 2.57 million drained from user accounts, trading temporarily halted |
| Cause | Logged-in sessions abused via a tampered third-party performance monitoring script |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On October 29, due to a breach at an external supplier, Polymarket switched the exchange to cancel-only mode and briefly halted trading [Official].
- Trading resumed about an hour later, and the company promised full compensation to affected users [Official].
- BleepingComputer traced about USD 2.57 million worth of POL moved from the attacker's wallet [Reported].

## 2. Attack Techniques

- The malicious script was served from a subdomain of web performance monitoring service DebugBear; DebugBear confirmed the breach and advised customers to remove its RUM code. [Reported] ([BleepingComputer, Polymarket halts trading after crypto-draining script breach, $2.5M traced (2026.10.29)](https://bleepingcomputer.com/news/security/polymarket-halts-trading-after-crypto-draining-script-breach-25m-traced))
- The script checked whether the visitor was logged in, then used the existing trading session to sell positions or move tokens to the attacker's wallet. [Reported] ([BleepingComputer, Polymarket halts trading after crypto-draining script breach, $2.5M traced (2026.10.29)](https://bleepingcomputer.com/news/security/polymarket-halts-trading-after-crypto-draining-script-breach-25m-traced))
- How DebugBear was breached has not been revealed. [Reported] ([BleepingComputer, Polymarket halts trading after crypto-draining script breach, $2.5M traced (2026.10.29)](https://bleepingcomputer.com/news/security/polymarket-halts-trading-after-crypto-draining-script-breach-25m-traced))

## 3. Prevention Checkpoints

- **Third-party scripts:** Do not load third-party analytics or monitoring scripts on payment and trading screens, or block altered scripts with version pinning and SRI/CSP.
- **Trading sessions:** Require re-confirmation separate from the session (signature, additional authentication) for high-risk actions such as withdrawals and token transfers.
- **Catching it earlier:** Automatically block transfers from multiple accounts to the same wallet within a short time.

## References

- BleepingComputer, Polymarket halts trading after crypto-draining script breach, $2.5M traced (2026.10.29): https://bleepingcomputer.com/news/security/polymarket-halts-trading-after-crypto-draining-script-breach-25m-traced

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
