# [Incident Record] LexisNexis Legal & Professional (USA)

> Summary: Some servers of a legal information company breached; pre-2020 customer data leaked. Attacker claims exploitation of unpatched React2Shell.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0303-LEXISNEXIS |
| Target | LexisNexis Legal & Professional (USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.3 |
| Type | Data leak |
| Damage | Access to some servers holding pre-2020 legacy customer data |
| Cause | Claimed exploitation of unpatched React2Shell vulnerability; company has not confirmed the path |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Legal and analytics information company LexisNexis Legal & Professional confirmed unauthorized access to some servers on March 3 [Official].
- The company said the servers mainly held pre-2020 legacy data and contained no SSNs, driver's licenses or financial information [Official].
- FulcrumSec claimed responsibility, claiming theft of 3.9 million records and about 400,000 cloud user profiles [Claimed].

## 2. Attack Techniques

- The attacker claimed it entered the AWS environment on February 24 through the React2Shell vulnerability in an unpatched React front-end app. [Claimed] ([BleepingComputer, LexisNexis confirms data breach as hackers leak stolen files (2026.3)](https://www.bleepingcomputer.com/news/security/lexisnexis-confirms-data-breach-as-hackers-leak-stolen-files/))
- The company only confirmed unauthorized access to "a limited number of servers" and did not disclose the intrusion path or date. [Official] ([BleepingComputer, LexisNexis confirms data breach as hackers leak stolen files (2026.3)](https://www.bleepingcomputer.com/news/security/lexisnexis-confirms-data-breach-as-hackers-leak-stolen-files/))
- Leaked items are customer names, user IDs, business contact details, products used, survey responses (including IPs) and support tickets. [Official] ([BleepingComputer, LexisNexis confirms data breach as hackers leak stolen files (2026.3)](https://www.bleepingcomputer.com/news/security/lexisnexis-confirms-data-breach-as-hackers-leak-stolen-files/))
- The attacker claimed that 53 AWS Secrets Manager secrets were in plaintext and that one ECS task role could read all secrets. [Claimed] ([BleepingComputer, LexisNexis confirms data breach as hackers leak stolen files (2026.3)](https://www.bleepingcomputer.com/news/security/lexisnexis-confirms-data-breach-as-hackers-leak-stolen-files/))

## 3. Prevention Checkpoints

- **External web front-ends:** For frameworks with public vulnerabilities such as React Server Components, patch exposed apps first and immediately. (based on inferred path)
- **Cloud secrets:** Split permissions so task roles (IAM) can read only the secrets they need. (based on inferred path)
- **Legacy data:** Delete unused pre-2020 data or store it separately.

## References

- BleepingComputer, LexisNexis confirms data breach as hackers leak stolen files (2026.3.3): https://www.bleepingcomputer.com/news/security/lexisnexis-confirms-data-breach-as-hackers-leak-stolen-files/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
