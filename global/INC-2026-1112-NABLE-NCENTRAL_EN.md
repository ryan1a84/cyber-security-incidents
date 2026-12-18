# [Incident Record] N-able N-central 4EverAble2Shell (multiple countries)

> Summary: 21+ N-central servers (7 countries). Exploited right after PoC release; even the latest hotfix was breached.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-NABLE-NCENTRAL |
| Target | N-able N-central 4EverAble2Shell (multiple countries) |
| Category | Overseas |
| Occurred | 11.12 |
| Disclosed | 11.12 |
| Type | Mass vulnerability exploitation |
| Damage | 21+ N-central servers (7 countries) |
| Cause | Exploited right after PoC release; even the latest hotfix was breached |
| Impact Scale | Medium |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On November 12 a researcher released a PoC for the N-central attack chain 4EverAble2Shell; scanning began at 08:30 UTC the same day and actual attacks from 09:16 UTC [Reported].
- According to Huntback, 21+ production servers in the US, Canada, South Africa, the UK, Germany, France and Sweden were breached, 19 of which were on the latest hotfix (HF2) [Reported].

## 2. Attack Techniques

- The chain combines an Apache Axis vulnerability (CVE-2026-90436) with an N-central privilege escalation flaw. [Reported] ([BleepingComputer, New N-able 4EverAble2Shell zero-day exploited hours after PoC released (2026.11.12)](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/))
- After executing commands as the 'nable' service account, the attackers obtained root through a privileged helper and a symbolic link. [Reported] ([BleepingComputer, New N-able 4EverAble2Shell zero-day exploited hours after PoC released (2026.11.12)](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/))
- They installed the XMRig Monero miner with a shell script. The position could spread to managed client companies, but what was confirmed was mining. [Reported] ([BleepingComputer, New N-able 4EverAble2Shell zero-day exploited hours after PoC released (2026.11.12)](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/))
- N-able issued only temporary measures such as restricting some functions and suspending Intune integration, and further fixes were in development. [Official] ([BleepingComputer, New N-able 4EverAble2Shell zero-day exploited hours after PoC released (2026.11.12)](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/))

## 3. Prevention Checkpoints

- **RMM exposure:** Keep the N-central management server from being directly reachable from the internet and turn off legacy APIs.
- **Mining/root detection:** Detect CPU spikes and new root processes on management servers.
- **Client protection:** If the RMM server is suspect, stop script deployments going out to client companies.

## References

- BleepingComputer, New N-able 4EverAble2Shell zero-day exploited hours after PoC released (2026.11.12): https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
