# [Incident Record] Singapore Land Authority (SLA, Singapore)

> Summary: A development/test environment managed by IBM was breached, leaking names and NRICs of about 70,000 people. The test set contained real data that had not been de-identified.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0703-SINGAPORE-LAND-AUTHORITY |
| Target | Singapore Land Authority (SLA, Singapore) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.3 |
| Type | Data leak |
| Damage | Names, NRICs and property addresses of about 70,000 people leaked |
| Cause | Unauthorized access to a test environment managed by an outsourced processor (IBM); real data remained |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Singapore Land Authority was notified by IBM of unauthorized access to an IBM-managed cloud environment and disclosed it on July 3 [Official].
- The breached environment was the development and system integration test environment of the land registry systems (STARS, ELS). SLA said it is separate from production systems, so registry records were unaffected.
- NRIC is an identification number on par with a resident registration number, so the impact scale was classified as Large.

## 2. Attack Techniques

- IBM managed SLA's STARS/ELS development and integration test environment, and there was unauthorized access to this environment. [Official] ([SLA, Security Incident Involving an IBM-managed Cloud Environment (2026.07)](https://www.sla.gov.sg/news/press-release/security-incident-involving-an-ibm-managed-cloud-environment-/))
- The test set was supposed to contain only de-identified fake data, but personal data that had not been de-identified was mixed in. This set was created in 1998 and continuously updated since. [Official] ([SLA, Security Incident Involving an IBM-managed Cloud Environment (2026.07)](https://www.sla.gov.sg/news/press-release/security-incident-involving-an-ibm-managed-cloud-environment-/))
- Leaked items are names, NRIC numbers and property addresses, for about 70,000 people. [Official] ([SLA, Security Incident Involving an IBM-managed Cloud Environment (2026.07)](https://www.sla.gov.sg/news/press-release/security-incident-involving-an-ibm-managed-cloud-environment-/))
- IBM revoked access rights related to the environment, and SLA completed reports to the police and the Personal Data Protection Commission (PDPC). It only said how the intruder got in is under investigation. [Official] ([SLA, Security Incident Involving an IBM-managed Cloud Environment (2026.07)](https://www.sla.gov.sg/news/press-release/security-incident-involving-an-ibm-managed-cloud-environment-/))
- Where we looked: SLA press release, CM-Alliance July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Test data:** Check data for de-identification before loading it into development/test environments, and periodically recheck long-used test sets too.
- **Outsourced environments:** For development/test environments managed by an outsourced processor, the client should also receive and review account lists and access logs.
- **Identification numbers:** Remove identification numbers such as NRIC from test sets or replace them with fake values.

## References

- Singapore Land Authority, Security Incident Involving an IBM-managed Cloud Environment (2026.7.3): https://www.sla.gov.sg/news/press-release/security-incident-involving-an-ibm-managed-cloud-environment-/
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
