# [Incident Record] Ivanti Connect Secure Zero-Days (Multiple Countries)

> Summary: A small number of affected customers (number undisclosed); AD credentials stolen. A chain of 3 zero-days breached even fully patched VPN appliances.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1013-IVANTI-ICS-ZERODAY |
| Target | Ivanti Connect Secure Zero-Days (Multiple Countries) |
| Category | Overseas |
| Occurred | 10.1 |
| Disclosed | 10.13 |
| Type | Intrusion campaign |
| Damage | A small number of affected customers (number undisclosed); AD credentials stolen |
| Cause | Chain of authentication bypass, file write and privilege escalation; even fully patched appliances breached |
| Impact Scale | Medium |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- On October 13, Volexity disclosed an attack chaining 3 Ivanti Connect Secure zero-days, and Ivanti released a patch for CVE-2026-104935 the same day [Reported].
- Even appliances with the then-latest patch (22.8R2.4) were breached, and Ivanti said a small number of customers were affected [Official].
- CISA added it to KEV and directed federal agencies to take action and perform forensic checks by October 16 [Official].

## 2. Attack Techniques

- The attacker gained root by chaining a welcome.cgi authentication bypass, a wu.cgi race-condition file write, and a trust issue with DSCache settings in the dsinvoked broker. [Reported] ([Volexity, A Series of Unauthenticated Events: Chained Exploitation of Ivanti Connect Secure Zero-Days (2026.10.13)](https://www.volexity.com/blog/2026/10/13/a-series-of-unauthenticated-events-chained-exploitation-of-ivanti-connect-secure-zero-days/))
- The authentication bypass and file write are CVE-2026-104935 and the privilege escalation is CVE-2026-111357. Together with CVE-2026-118527, a file upload flaw exploited in the same chain, they are fixed in 25.1.1.3 and 22.8R2.6; the October 13 patches (25.1.1.2, 22.8R2.5) alone are not enough. CISA added the latter two to KEV on October 30. [Reported] ([SecurityWeek, Ivanti Patches Two More Zero-Days Exploited in Connect Secure Attack Chain (2026.11.2)](https://www.securityweek.com/ivanti-patches-two-more-zero-days-exploited-in-connect-secure-attack-chain/amp/))
- Ivanti said it had fixed some of the vulnerabilities in 25.1.3.0 in July and the exploitation occurred while it was backporting to the other supported versions. [Official] ([Help Net Security, Attackers chained three Ivanti zero-days to gain root on fully patched VPN appliances (2026.10.14)](https://www.helpnetsecurity.com/2026/10/14/ivanti-zero-days-gain-root-patched-vpn-appliances/))
- The attacker (UTA0576) extracted LDAP domain credentials stored on the appliance, then used the AD service account to look for LAPS passwords and BitLocker recovery keys and carried out Kerberoasting and password spraying. [Reported] ([Volexity, A Series of Unauthenticated Events: Chained Exploitation of Ivanti Connect Secure Zero-Days (2026.10.13)](https://www.volexity.com/blog/2026/10/13/a-series-of-unauthenticated-events-chained-exploitation-of-ivanti-connect-secure-zero-days/))
- The attacker tampered with audit and debug logs to erase traces, and Volexity warned that Ivanti's integrity checking tool might not catch it. [Reported] ([Help Net Security, Attackers chained three Ivanti zero-days to gain root on fully patched VPN appliances (2026.10.14)](https://www.helpnetsecurity.com/2026/10/14/ivanti-zero-days-gain-root-patched-vpn-appliances/))

## 3. Prevention Checkpoints

- **VPN appliances:** Confirm the version is 25.1.1.3, 22.8R2.6 or later, and run external integrity checks and forensics alongside patching.
- **Appliance-linked accounts:** Reduce the privileges of AD service accounts connected to VPN appliances and rotate them regularly.
- **Off-box log storage:** Send appliance logs off-box in real time to guard against tampering.

## References

- Volexity, A Series of Unauthenticated Events: Chained Exploitation of Ivanti Connect Secure Zero-Days (2026.10.13): https://www.volexity.com/blog/2026/10/13/a-series-of-unauthenticated-events-chained-exploitation-of-ivanti-connect-secure-zero-days/
- Help Net Security, Attackers chained three Ivanti zero-days to gain root on fully patched VPN appliances (2026.10.14): https://www.helpnetsecurity.com/2026/10/14/ivanti-zero-days-gain-root-patched-vpn-appliances/
- SecurityWeek, Ivanti Patches Two More Zero-Days Exploited in Connect Secure Attack Chain (2026.11.2): https://www.securityweek.com/ivanti-patches-two-more-zero-days-exploited-in-connect-secure-attack-chain/amp/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
