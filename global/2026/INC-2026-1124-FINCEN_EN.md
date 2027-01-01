# [Incident Record] FinCEN (US Department of the Treasury) (USA)

> Summary: BSA e-filing batch submission halted; filing deadline extended to 12.30. Unauthorized access to some systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-FINCEN |
| Target | FinCEN (US Department of the Treasury) (USA) |
| Category | Overseas |
| Occurred | 11.18 |
| Disclosed | 11.24 |
| Type | Service outage |
| Damage | BSA e-filing batch submission halted; filing deadline extended to 12.30 |
| Cause | Unauthorized access to some systems; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The US Treasury's Financial Crimes Enforcement Network (FinCEN) confirmed unauthorized access to some systems and took the e-filing system down [Official].
- It postponed BSA filings due between November 18 and December 29 to December 30, and also extended the beneficial ownership information (BOI) reporting deadline [Official].

## 2. Attack Techniques

- FinCEN said the attacker gained unauthorized access to part of its systems and that it is investigating the scope and impact. [Official] ([BankInfoSecurity, Treasury FinCEN Cyber Incident Disrupts Regulatory Filings (2026.11)](https://www.bankinfosecurity.com/treasury-fincen-cyber-incident-disrupts-regulatory-filings-a-33523))
- BSA E-Filing batch transmission (SDTM) failed from the evening of November 18, and batch submission was blocked for about a week. [Reported] ([BankInfoSecurity, Treasury FinCEN Cyber Incident Disrupts Regulatory Filings (2026.11)](https://www.bankinfosecurity.com/treasury-fincen-cyber-incident-disrupts-regulatory-filings-a-33523))
- The intrusion method and vulnerability type are undisclosed. It is investigating with the FBI and CISA. Where we looked: BankInfoSecurity, security media searches. [Reported] ([BankInfoSecurity, Treasury FinCEN Cyber Incident Disrupts Regulatory Filings (2026.11)](https://www.bankinfosecurity.com/treasury-fincen-cyber-incident-disrupts-regulatory-filings-a-33523))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing accounts and access logs of external integration paths (batch transmission, APIs) that receive filings from financial institutions.
- **Fallback:** Define in advance a manual intake procedure and deadline-extension criteria for when batch transmission stops.

## References

- BankInfoSecurity, Treasury FinCEN Cyber Incident Disrupts Regulatory Filings (2026.11.25): https://www.bankinfosecurity.com/treasury-fincen-cyber-incident-disrupts-regulatory-filings-a-33523

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
