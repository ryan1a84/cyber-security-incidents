# [Incident Record] Zyxel GS1900 switch zero-day (48 countries)

> Summary: About 1,000 GS1900 switches taken over (48 countries). Unauthenticated out-of-bounds write zero-day bypassed the June patch.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1103-ZYXEL-GS1900-ZERODAY |
| Target | Zyxel GS1900 switch zero-day (48 countries) |
| Category | Overseas |
| Occurred | 8.17 |
| Disclosed | 11.3 |
| Type | Mass vulnerability exploitation |
| Damage | About 1,000 GS1900 switches taken over (48 countries) |
| Cause | Unauthenticated out-of-bounds write zero-day; June patch bypassed |
| Impact Scale | Large |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- On November 3, Zyxel issued an advisory for an unauthenticated command execution vulnerability (CVE-2026-107441) in 10 GS1900 switch models. Fixed firmware was released in late October [Reported].
- From mid-August, about 1,000 devices in 48 countries (996 by GreyNoise's count) were taken over [Reported].
- In September GreyNoise warned that this attack exploited CVE-2026-7273, patched in June, but Binarly said it was a separate zero-day [Reported].

## 2. Attack Techniques

- It is an out-of-bounds write vulnerability in the web management interface CGI; a crafted HTTP request alone executes OS commands without authentication. [Reported] ([BleepingComputer, Zyxel fixes zero-day exploited to hack nearly 1,000 network switches (2026.11.4)](https://www.bleepingcomputer.com/news/security/zyxel-fixes-zero-day-exploited-to-hack-nearly-1-000-network-switches/))
- The attacker corrupted a parameter counter before validation to bypass the June CVE-2026-7273 patch. Binarly confirmed the attack worked on all 10 firmware versions patched on September 28. [Reported] ([BleepingComputer, Zyxel fixes zero-day exploited to hack nearly 1,000 network switches (2026.11.4)](https://www.bleepingcomputer.com/news/security/zyxel-fixes-zero-day-exploited-to-hack-nearly-1-000-network-switches/))
- Jitterly and Sixzut malware variants were planted on the compromised devices. [Reported] ([SecurityWeek, Zyxel Switch Hacks Blamed on Patched Flaw Actually Exploited a Zero-Day (2026.11.5)](https://www.securityweek.com/zyxel-switch-hacks-blamed-on-patched-flaw-actually-exploited-a-zero-day/))
- Of the 996 victims GreyNoise identified, 564 still had factory default credentials. The intrusions themselves used the unauthenticated vulnerability. [Reported] ([GreyNoise, Open Season on Kapibala (2026.9.21)](https://www.greynoise.io/blog/open-season-on-kapibala-attacker-steals-government-records-wordpress-exploitation))
- The attacker is presumed to be a Chinese-speaking group (Kapibala), and GreyNoise linked it to the Red Heron campaign. [Reported] ([BleepingComputer, Zyxel fixes zero-day exploited to hack nearly 1,000 network switches (2026.11.4)](https://www.bleepingcomputer.com/news/security/zyxel-fixes-zero-day-exploited-to-hack-nearly-1-000-network-switches/))

## 3. Prevention Checkpoints

- **Switch management interface:** Separate the management web interface from the internet and user networks, open it only on the management network, and change default passwords.
- **Patch verification:** Keep tracking bypass reports even after patching, and separately check already-compromised devices for indicators of compromise.
- **Device monitoring:** Collect and review switch configuration changes and abnormal outbound communications.

## References

- BleepingComputer, Zyxel fixes zero-day exploited to hack nearly 1,000 network switches (2026.11.4): https://www.bleepingcomputer.com/news/security/zyxel-fixes-zero-day-exploited-to-hack-nearly-1-000-network-switches/
- SecurityWeek, Zyxel Switch Hacks Blamed on Patched Flaw Actually Exploited a Zero-Day (2026.11.5): https://www.securityweek.com/zyxel-switch-hacks-blamed-on-patched-flaw-actually-exploited-a-zero-day/
- GreyNoise, Open Season on Kapibala (2026.9.21): https://www.greynoise.io/blog/open-season-on-kapibala-attacker-steals-government-records-wordpress-exploitation

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
