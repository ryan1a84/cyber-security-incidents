# [Incident Record] 1Password (US)

> Summary: Some customer account information and recovery tokens, and source code leaked. Vaults not affected. Employee GitHub account taken over → malicious code deployed to the backend, CI/CD accessed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1125-1PASSWORD |
| Target | 1Password (US) |
| Category | Overseas |
| Occurred | Undisclosed (investigation began 11.19) |
| Disclosed | 11.25 |
| Type | Data leak |
| Damage | Some customer account information and recovery tokens, and source code leaked. Vaults not affected |
| Cause | Employee GitHub account taken over → malicious code deployed to the backend, CI/CD accessed |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Password management service 1Password said source code and customer account metadata were taken after an employee's company GitHub account was taken over [Official].
- It said customer vault contents and the apps and browser extensions were not affected [Official]. The number of affected customers was not disclosed.
- Follow-up (12.18): It began with a fake job interview task on November 14: a developer's personal device was infected, and the attacker moved over SSH to the work machine and stole a GitHub token [Reported].

## 2. Attack Techniques

- The attacker took over an employee's company GitHub account and took private source code. How the account was taken over was not disclosed. [Official] ([The Register, Hackers help themselves to 1Password's source code and customer data (2026.11)](https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317))
- With this access, the attacker deployed malicious code to backend services and extracted customer information. [Official] ([The Register, Hackers help themselves to 1Password's source code and customer data (2026.11)](https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317))
- The attacker also accessed CI/CD infrastructure holding production credentials, and the company rotated and revoked credentials that may have been exposed. [Official] ([The Register, Hackers help themselves to 1Password's source code and customer data (2026.11)](https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317))
- The leaked items are login names and emails, account IDs, creation and last access times, and tokens from invitation, provisioning and recovery emails. The company said the tokens alone cannot be used to log in. [Official] ([The Register, Hackers help themselves to 1Password's source code and customer data (2026.11)](https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317))

## 3. Prevention Checkpoints

- **Developer accounts:** Require phishing-resistant MFA on company GitHub accounts and reduce the scope and lifetime of personal tokens.
- **Deployment path:** Enforce review and signing steps so that GitHub permissions alone cannot deploy code to the production backend.
- **CI/CD secrets:** Switch build pipeline secrets to short-lived credentials and monitor access logs.

## References

- The Register, Hackers help themselves to 1Password's source code and customer data (2026.11.26): https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317
- SecurityWeek, Fake Job Interview Led to 1Password Data Breach (2026.12.18): https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
