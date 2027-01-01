# [Incident Record] Premise Health (US)

> Summary: 2.76 million patients (SSNs, medical information). An employee exfiltrated company data without authorization for about 6 months (insider).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-PREMISE-HEALTH |
| Target | Premise Health (US) |
| Category | Overseas |
| Occurred | 3.26 (discovered 9.18) |
| Disclosed | 11.12 |
| Type | Data leak (insider) |
| Damage | 2.76 million patients (SSNs, medical information) |
| Cause | An employee exfiltrated company data without authorization for about 6 months (insider) |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Onsite healthcare provider Premise Health disclosed unauthorized data exfiltration by an employee [Official]. It said it was not hacking or ransomware.
- Filings in 5 states, including 262,000 in Texas, total about 417,000 people; the nationwide total is undisclosed [Reported].
- Follow-up (12.21): The number affected rose to 2.76 million on the HHS portal [Reported].

## 2. Attack Techniques

- From around March 26, an employee violated security policy and siphoned off company data; it was discovered on September 18. [Official] ([BankInfoSecurity, Premise Health Insider Breach Could Affect Millions (2026.11)](https://www.bankinfosecurity.com/premise-health-insider-breach-could-affect-millions-a-33377))
- The company revoked the employee's credentials and system access, terminated the employee and notified law enforcement. [Official] ([BankInfoSecurity, Premise Health Insider Breach Could Affect Millions (2026.11)](https://www.bankinfosecurity.com/premise-health-insider-breach-could-affect-millions-a-33377))
- The exfiltration method and the employee's role were not disclosed. We regard it as long-term exfiltration using legitimate account privileges. [Inferred]

## 3. Prevention Checkpoints

- **Employee lookup permissions:** Narrow permissions so only the patients required by the job can be looked up.
- **Bulk exfiltration detection:** Catch long-term bulk lookups and downloads by a single account with DLP and UEBA. 6 months is far too long.

## References

- BankInfoSecurity, Premise Health Insider Breach Could Affect Millions (2026.11.12): https://www.bankinfosecurity.com/premise-health-insider-breach-could-affect-millions-a-33377
- HIPAA Journal, Premise Health Insider Data Theft Incident Affects 2.76M Patients (2026.12.21): https://www.hipaajournal.com/premise-health-telecare-corp-enara-health-data-breaches/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
