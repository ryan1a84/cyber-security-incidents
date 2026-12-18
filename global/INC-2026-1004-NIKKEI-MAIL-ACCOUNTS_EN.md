# [Incident Record] Nikkei (employee Google and MS email accounts, Japan)

> Summary: Two employee email accounts taken over; information of 1,646 people exposed and about 9,000 phishing emails sent. Account takeover path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1004-NIKKEI-MAIL-ACCOUNTS |
| Target | Nikkei (employee Google and MS email accounts, Japan) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.4 |
| Type | Data leak |
| Damage | Names and emails of 1,646 employees and business contacts, about 9,000 phishing emails |
| Cause | Employee Google Workspace and M365 accounts taken over; takeover path undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Nikkei disclosed breaches of two employee email accounts in a Sunday notice [Official].
- In late July a Google Workspace account was breached, exposing the names and email addresses of up to 1,646 employees and business contacts; the company learned of it in early August through a Google alert [Official].
- In September a Microsoft 365 account was breached, and on September 30 about 9,000 phishing emails containing links to malicious sites were sent to employees and news sources [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The company stated that passwords were changed for both accounts and no unauthorized logins were confirmed afterward. [Official] ([BleepingComputer, Nikkei discloses breaches of employees' Microsoft, Google email accounts (2026.10.6)](https://www.bleepingcomputer.com/news/security/nikkei-discloses-breaches-of-employees-microsoft-google-email-accounts/))
- How the accounts were taken over (phishing, password reuse, whether MFA was used) and whether the two cases are related was not disclosed. [Reported] ([BleepingComputer, Nikkei discloses breaches of employees' Microsoft, Google email accounts (2026.10.6)](https://www.bleepingcomputer.com/news/security/nikkei-discloses-breaches-of-employees-microsoft-google-email-accounts/))
- Where we looked: BleepingComputer report quoting the Nikkei notice; reports on the same company's October follow-up notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Enforce phishing-resistant MFA (FIDO keys, etc.) on work email accounts and restrict external access conditions.
- **Email account abuse:** When bulk sending occurs from one account in a short time, automatically block sending and cut the session.

## References

- BleepingComputer, Nikkei discloses breaches of employees' Microsoft, Google email accounts (2026.10.6): https://www.bleepingcomputer.com/news/security/nikkei-discloses-breaches-of-employees-microsoft-google-email-accounts/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
