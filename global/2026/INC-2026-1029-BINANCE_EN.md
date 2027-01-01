# [Incident Record] Binance (crypto asset exchange, global)

> Summary: About $6.3 billion stolen, about $2.85 billion frozen/blocked. Developer PC infection (tampered package, fake recruitment task) → theft of deployment credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1029-BINANCE |
| Target | Binance (crypto asset exchange, global) |
| Category | Overseas |
| Occurred | 10.29 (initial infection 2026.6) |
| Disclosed | 10.29 |
| Type | Crypto asset theft |
| Damage | About $6.3 billion stolen, about $2.85 billion frozen/blocked |
| Cause | Developer PC infection (tampered package, fake recruitment task) → theft of deployment credentials |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Starting at 20:05 UTC on October 29, about $6.3 billion was drained from 10 blockchains over about 20 minutes, and Binance confirmed the breach the same day [Reported].
- It published a post-mortem on November 3, tallying the frozen/blocked amount at about $2.85 billion [Reported].
- TRM and Chainalysis attributed it to North Korea's TraderTraitor (Lazarus), and the FBI also named North Korea [Reported].

## 2. Attack Techniques

- In June, an engineer received a tampered package while installing an AI coding tool. The device was replaced, but wallet team information had already been taken. [Reported] ([Cointelegraph, Report on Binance post-mortem (fake job interviews, tampered AI tool) (2026.11.3)](https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack))
- In September, an attacker posing as a recruiter sent a malicious file disguised as a coding task and infected an engineer's PC. [Reported] ([Cointelegraph, Report on Binance post-mortem (fake job interviews, tampered AI tool) (2026.11.3)](https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack))
- On October 20, using the infected PC and an internal AI tool, the attacker went further into two engineers' systems and obtained deployment credentials. [Reported] ([Cointelegraph, Report on Binance post-mortem (fake job interviews, tampered AI tool) (2026.11.3)](https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack))
- On October 29, the attacker planted malware in the wallet infrastructure and moved funds outside the normal withdrawal process via the internal wallet signing service. Transfers continued via EIP-7702 permissions even after withdrawals were halted. [Reported] ([Cointelegraph, Report on Binance post-mortem (fake job interviews, tampered AI tool) (2026.11.3)](https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack))
- Binance said there is no evidence of wallet private key leakage and that it "was not a one-click attack." [Official] ([BleepingComputer, Binance links $6.3 billion crypto theft to compromised DevOps laptop (2026.10.30)](https://bleepingcomputer.com/news/security/binance-links-63-billion-crypto-theft-to-compromised-devops-laptop))

## 3. Prevention Checkpoints

- **Developer PCs:** Open recruitment tasks and external packages only in isolated environments, and keep a package installation allowlist on wallet team PCs. (based on inferred path)
- **Deployment credentials:** Switch deployment credentials to short-lived tokens and require another person's approval for wallet infrastructure deployments.
- **Signing service:** Automatically block signing requests outside the normal withdrawal path and bulk transfers in a short time.

## References

- BleepingComputer, Binance links $6.3 billion crypto theft to compromised DevOps laptop (2026.10.30): https://bleepingcomputer.com/news/security/binance-links-63-billion-crypto-theft-to-compromised-devops-laptop
- Cointelegraph, Report on Binance post-mortem (fake job interviews, tampered AI tool) (2026.11.3): https://cointelegraph.com/news/binance-fake-job-interviews-compromised-ai-tool-hack

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
