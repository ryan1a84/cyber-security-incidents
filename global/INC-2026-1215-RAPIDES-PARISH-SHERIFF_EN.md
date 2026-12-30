# [Incident Record] Rapides Parish Sheriff's Office (Louisiana, USA)

> Summary: Inmate lookup site offline, no spread to other servers. Unauthenticated exploitation of NemesIIS, a .NET Framework flaw on IIS servers.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-RAPIDES-PARISH-SHERIFF |
| Target | Rapides Parish Sheriff's Office (Louisiana, USA) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.15 |
| Type | Unauthorized access |
| Damage | Inmate lookup site offline, no spread to other servers |
| Cause | Unauthenticated exploitation of NemesIIS, a .NET Framework flaw on IIS servers |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- The Rapides Parish Sheriff's Office in Louisiana said on December 15 that it took its public inmate lookup site offline after state police told it that it was a target of a cyberattack. [Reported]
- The server was quarantined and the attack did not spread. The lookup stays closed while a replacement server is set up. [Reported]

## 2. Attack Techniques

- Attackers exploited the NemesIIS flaw, which lets them reach vulnerable servers without a username, password or any employee action. [Reported] ([KALB, Rapides Parish inmate inquiry website locked down due to cyber threat (2026.12)](https://www.kalb.com/2026/12/16/rapides-inmate-inquiry-website-locked-down-due-cyber-threat/))
- The state police cyber unit issued an advisory on December 8, the day Microsoft released patches. The office says it has since installed additional patches. [Reported] ([KALB, Rapides Parish inmate inquiry website locked down due to cyber threat (2026.12)](https://www.kalb.com/2026/12/16/rapides-inmate-inquiry-website-locked-down-due-cyber-threat/))
- Where we looked: KALB.

## 3. Prevention Checkpoints

- **Patch on alert day:** Patch unauthenticated remote code execution flaws the day an alert arrives, or take the server off the internet.
- **Isolate lookup servers:** Keep only a copy of needed data on public lookup servers and do not connect them directly to internal systems.

## References

- KALB, Rapides Parish inmate inquiry website locked down due to cyber threat (2026.12.15): https://www.kalb.com/2026/12/16/rapides-inmate-inquiry-website-locked-down-due-cyber-threat/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
