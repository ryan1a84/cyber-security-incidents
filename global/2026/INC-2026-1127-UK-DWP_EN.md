# [Incident Record] UK Department for Work and Pensions (DWP) (UK)

> Summary: Public online services suspended (pension and benefit payments continued). Undisclosed. The Prime Minister said the attack used AI tools.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-UK-DWP |
| Target | UK Department for Work and Pensions (DWP) (UK) |
| Category | Overseas |
| Occurred | 11.26 |
| Disclosed | 11.27 |
| Type | Service outage |
| Damage | Public online services suspended (pension and benefit payments continued) |
| Cause | Undisclosed. The Prime Minister said the attack used AI tools |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The UK Department for Work and Pensions (DWP) detected suspicious activity on November 26 and took several online services down [Official].
- Customers could not access accounts, apply for or change claims, or submit evidence, but regular pension and benefit payments continued [Reported].

## 2. Attack Techniques

- The Prime Minister said the investigation indicated an attack using AI tools. [Official] ([Pensions Age, DWP cyber-attack 'enabled using AI tools', PM confirms (2026.11)](https://www.pensionsage.com/pa/DWP-cyber-attack-enabled-using-AI-tools-PM-confirms.php))
- It was said there is no evidence that personal data was taken. [Official] ([Pensions Age, DWP cyber-attack 'enabled using AI tools', PM confirms (2026.11)](https://www.pensionsage.com/pa/DWP-cyber-attack-enabled-using-AI-tools-PM-confirms.php))
- The intrusion method and vulnerability type are undisclosed. Where we looked: Pensions Age, security media search. [Reported] ([Pensions Age, DWP cyber-attack 'enabled using AI tools', PM confirms (2026.11)](https://www.pensionsage.com/pa/DWP-cyber-attack-enabled-using-AI-tools-PM-confirms.php))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Put automated attack detection and anomalous traffic blocking at the externally exposed points of public services.
- **Service continuity:** Run payment operations separately so they continue even if online channels stop.

## References

- Pensions Age, DWP cyber-attack 'enabled using AI tools', PM confirms (2026.11.30): https://www.pensionsage.com/pa/DWP-cyber-attack-enabled-using-AI-tools-PM-confirms.php

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
