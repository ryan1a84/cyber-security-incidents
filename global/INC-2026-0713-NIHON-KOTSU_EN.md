# [Incident Record] Nihon Kotsu (일본교통) (Japan)

> Summary: Dispatch and reservation systems of Japan's largest taxi company halted. Malware infection; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0713-NIHON-KOTSU |
| Target | Nihon Kotsu (Japan) |
| Category | Overseas |
| Occurred | 7.11 |
| Disclosed | 7.13 |
| Type | Service outage |
| Damage | Dispatch and reservation systems halted; maternity taxi service suspended |
| Cause | Illegal external access (malware infection); path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Nihon Kotsu, Japan's largest taxi and hire car company, announced that it confirmed illegal external access (malware infection) to its internal systems early on July 11 (Sat) [Official].
- It cut off hire car service, web reservations, reservation management, phone dispatch and some internal systems, and suspended maternity-only taxi service in Tokyo, Yokohama and elsewhere.
- On July 15, the AiLock ransomware group claimed responsibility and threatened to release data [Claimed].

## 2. Attack Techniques

- The company confirmed illegal external access (malware infection) to internal systems, isolated the systems and brought in external experts. [Official] ([BleepingComputer, Japan's largest taxi operator shuts systems after cyberattack (2026.07)](https://www.bleepingcomputer.com/news/security/japans-largest-taxi-operator-shuts-systems-after-cyberattack/))
- As of July 13, the phone dispatch system had not been restored. The company said data leakage was under investigation. [Reported] ([BleepingComputer, Japan's largest taxi operator shuts systems after cyberattack (2026.07)](https://www.bleepingcomputer.com/news/security/japans-largest-taxi-operator-shuts-systems-after-cyberattack/))
- The AiLock group claimed responsibility. [Claimed] ([Comparitech, Ransomware roundup: July 2026 (2026.08)](https://www.comparitech.com/news/ransomware-roundup-july-2026/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: BleepingComputer, Comparitech July ransomware roundup. [Reported] ([BleepingComputer, Japan's largest taxi operator shuts systems after cyberattack (2026.07)](https://www.bleepingcomputer.com/news/security/japans-largest-taxi-operator-shuts-systems-after-cyberattack/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking patches on externally accessible VPN and remote access devices and MFA on admin accounts.
- **Core services:** Separate systems whose outage immediately stops customers, such as dispatch, from the business network, and set up manual switchover procedures.

## References

- BleepingComputer, Japan's largest taxi company shuts down systems after cyberattack (2026.7.13, updated 7.15): https://www.bleepingcomputer.com/news/security/japans-largest-taxi-operator-shuts-systems-after-cyberattack/
- Comparitech, Ransomware roundup: July 2026 (2026.8.5): https://www.comparitech.com/news/ransomware-roundup-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
