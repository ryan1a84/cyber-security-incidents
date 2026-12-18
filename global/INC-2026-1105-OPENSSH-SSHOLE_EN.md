# [Incident Record] OpenSSH SSHole (multiple countries)

> Summary: 16 successful GreyNoise-observed chains (as of 11.9), linked to botnets and mining. Exploited 1–2 days after the patch was released; authentication bypass on locked accounts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1105-OPENSSH-SSHOLE |
| Target | OpenSSH SSHole (multiple countries) |
| Category | Overseas |
| Occurred | 11.5 |
| Disclosed | 11.5 |
| Type | Mass vulnerability exploitation |
| Damage | 16 successful GreyNoise-observed chains (as of 11.9), linked to botnets and mining |
| Cause | Exploited 1–2 days after the patch was released; authentication bypass on locked accounts |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- OpenSSH fixed SSHole (CVE-2026-123158) in 10.6p2 on November 5, and a PoC appeared about 4 hours later [Official].
- Attack attempts began the same day, and GreyNoise recorded the first successful real-world attack on November 7. As of November 9 there were 16 successful chains (6 IPs) [Reported].

## 2. Attack Techniques

- On musl-based Linux (Alpine and others), login succeeds on accounts whose password hash is "*" (password login disabled). [Reported] ([BleepingComputer, Hackers exploit SSHole OpenSSH flaw to breach Linux systems (2026.11.9)](https://bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems))
- When a very long password is entered, the musl hash function errors out and returns "*", which OpenSSH treats as a match. [Reported] ([BleepingComputer, Hackers exploit SSHole OpenSSH flaw to breach Linux systems (2026.11.9)](https://bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems))
- The attackers performed reconnaissance, cloud metadata queries and authorized_keys changes; in one case they gained root and planted the remote control tool TAC Agent. [Reported] ([BleepingComputer, Hackers exploit SSHole OpenSSH flaw to breach Linux systems (2026.11.9)](https://bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems))
- watchTower linked it to botnet and mining activity. [Reported] ([BleepingComputer, Hackers exploit SSHole OpenSSH flaw to breach Linux systems (2026.11.9)](https://bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems))

## 3. Prevention Checkpoints

- **Patching:** Upgrade OpenSSH on musl-based servers to 10.6p2 or later, or disable password authentication.
- **Locked accounts:** Look for successful logins and new SSH keys on accounts whose shadow value is "*".

## References

- BleepingComputer, Hackers exploit SSHole OpenSSH flaw to breach Linux systems (2026.11.9): https://bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
