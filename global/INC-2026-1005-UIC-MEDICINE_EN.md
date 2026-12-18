# [Incident Record] University of Illinois Chicago College of Medicine (USA)

> Summary: Some medical school systems halted by ransomware and some data stolen. No impact on patient care; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1005-UIC-MEDICINE |
| Target | University of Illinois Chicago College of Medicine (USA) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.5 |
| Type | Ransomware |
| Damage | Some medical school systems halted, some server data stolen |
| Cause | Ransomware (Booba claimed); intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The University of Illinois Chicago (UIC) confirmed a ransomware attack that blocked some College of Medicine systems, and stated that some information was stolen from servers [Official].
- The main network and UI Health patient care were not affected, and all systems were restored [Official].
- New group Booba claimed to have taken 344GB [Claimed].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The intrusion method was not disclosed. SentinelOne views Booba as a rebrand of Frag ransomware. [Reported] ([The Record, University of Illinois Chicago affected by ransomware attack on medical school (2026.10.5)](https://therecord.media/ransomware-university-illinois-chicago))
- Where we looked: The Record report quoting the university announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Centrally inventory servers and remote access paths operated at the individual college level, and align their patching and MFA.
- **Damage reduction:** Maintain the current structure separating medical school research and academic systems from the clinical network, and shorten recovery time with isolated backups.

## References

- The Record, University of Illinois Chicago affected by ransomware attack on medical school (2026.10.5): https://therecord.media/ransomware-university-illinois-chicago

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
