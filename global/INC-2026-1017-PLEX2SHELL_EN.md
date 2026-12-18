# [Incident Record] Plex2Shell (multiple countries)

> Summary: Number of affected servers undisclosed; miners and proxies installed. Unpatched Plex servers exploited one day after PoC release.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1017-PLEX2SHELL |
| Target | Plex2Shell (multiple countries) |
| Category | Overseas |
| Occurred | 10.17 |
| Disclosed | 10.17 |
| Type | Mass vulnerability exploitation |
| Damage | Number of affected servers undisclosed; miners and proxies installed |
| Cause | Unauthenticated RCE chain exploited one day after PoC release |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A PoC for an unauthenticated remote code execution chain (Plex2Shell) combining four Plex Media Server vulnerabilities was released on October 16, and real-world exploitation was observed the next day [Reported].
- Plex had released a fix on September 1 and recommended updating [Reported].
- The number of affected servers was not disclosed.

## 2. Attack Techniques

- Chaining CVE-2026-96652, 96654, 96655 and 96656 allows code execution with Plex service privileges without authentication. [Reported] ([SecurityWeek, Plex2Shell Exploit Chain Weaponized Against Plex Servers Hours After Disclosure (2026.10.19)](https://www.securityweek.com/plex2shell-exploit-chain-weaponized-against-plex-servers-hours-after-disclosure/))
- A researcher running a honeypot with a vulnerable version observed the first exploitation on October 17. [Reported] ([SecurityWeek, Plex2Shell Exploit Chain Weaponized Against Plex Servers Hours After Disclosure (2026.10.19)](https://www.securityweek.com/plex2shell-exploit-chain-weaponized-against-plex-servers-hours-after-disclosure/))
- The attackers installed an XMRig-based miner and a proxy program (myawesomeproxy). The researcher warned that residential IPs could be abused to access corporate VPNs and mail. [Reported] ([SecurityWeek, Plex2Shell Exploit Chain Weaponized Against Plex Servers Hours After Disclosure (2026.10.19)](https://www.securityweek.com/plex2shell-exploit-chain-weaponized-against-plex-servers-hours-after-disclosure/))

## 3. Prevention Checkpoints

- **Exposed servers:** Update internet-facing Plex servers to the latest version, and close them if remote access is not needed.
- **Response to PoC release:** Treat the PoC release date as the patch deadline.
- **Checking for infection:** Check for mining processes and unfamiliar proxy traffic.

## References

- SecurityWeek, Plex2Shell Exploit Chain Weaponized Against Plex Servers Hours After Disclosure (2026.10.19): https://www.securityweek.com/plex2shell-exploit-chain-weaponized-against-plex-servers-hours-after-disclosure/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
