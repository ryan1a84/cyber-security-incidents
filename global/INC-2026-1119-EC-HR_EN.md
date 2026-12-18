# [Incident Record] European Commission HR systems (EU (Belgium))

> Summary: HR (Sysper) and medical expense reimbursement systems down for more than 10 days. Undisclosed. A spokesperson mentioned an attack using AI tools.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1119-EC-HR |
| Target | European Commission HR systems (EU (Belgium)) |
| Category | Overseas |
| Occurred | Detected 10.22 (confirmed 10.26) |
| Disclosed | 11.19 |
| Type | Service outage |
| Damage | HR (Sysper) and medical expense reimbursement systems down for more than 10 days |
| Cause | Undisclosed. A spokesperson mentioned an attack using AI tools |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The European Commission said it took several internal apps down due to a cyberattack and has restored most of them [Official].
- Politico reported that the HR system Sysper, the medical reimbursement system MyPMO and the translation system were down for more than 10 days [Reported].

## 2. Attack Techniques

- A spokesperson confirmed the attacker used AI tools but did not name the tools. [Official] ([SecurityWeek, European Commission Confirms AI-Assisted Cyberattack Disrupted Services (2026.11)](https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/))
- The Commission said there was no evidence of staff data being leaked and that it was not aware of any ransom demand. [Official] ([SecurityWeek, European Commission Confirms AI-Assisted Cyberattack Disrupted Services (2026.11)](https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: SecurityWeek, security media search. [Reported] ([SecurityWeek, European Commission Confirms AI-Assisted Cyberattack Disrupted Services (2026.11)](https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check administrator accounts and external access paths that reach HR and payroll systems.
- **AI-automated attacks:** Add automated reconnaissance that sweeps many endpoints in a short time to detection rules.

## References

- SecurityWeek, European Commission Confirms AI-Assisted Cyberattack Disrupted Services (2026.11.20): https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
