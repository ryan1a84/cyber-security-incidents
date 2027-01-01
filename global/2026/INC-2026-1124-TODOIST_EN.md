# [Incident Record] Todoist (task management SaaS, Doist)

> Summary: Emails, password hashes and API tokens of about 6% of customers. Source repository accessed with stolen credentials, then cloud entered via employee account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-TODOIST |
| Target | Todoist (task management SaaS, Doist) |
| Category | Overseas |
| Occurred | 11.22–11.23 |
| Disclosed | 11.24 |
| Type | Data leak |
| Damage | Emails, password hashes and API tokens of about 6% of customers |
| Cause | Source repository accessed with stolen credentials, then cloud entered via employee account |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Task management service Todoist said on November 24 that data of about 6% of its customers had been stolen [Official].
- Along with emails, password hashes and sign-up dates, API tokens and Slack integration tokens were also taken [Reported].

## 2. Attack Techniques

- The attacker accessed the version control system and source code with stolen credentials. [Official] ([TechCrunch, Todoist confirms 6% of customers' details were stolen in data breach (2026.11)](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/))
- The attacker then changed employee access controls and entered cloud infrastructure with an employee work account. [Reported] ([TechCrunch, Todoist confirms 6% of customers' details were stolen in data breach (2026.11)](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/))
- For about 0.001% of users, tasks and comments were searched for credentials to other services, and mail information was also viewed via Outlook add-in permissions. [Reported] ([TechCrunch, Todoist confirms 6% of customers' details were stolen in data breach (2026.11)](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/))
- It said the source code was not tampered with. [Official] ([TechCrunch, Todoist confirms 6% of customers' details were stolen in data breach (2026.11)](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/))

## 3. Prevention Checkpoints

- **Development accounts:** Apply MFA to version control system accounts and remove cloud keys from repositories.
- **Permission changes:** Guard changes to employee access controls with real-time alerts and two-person approval.
- **Integration tokens:** Have a procedure to revoke API/integration tokens in bulk.

## References

- TechCrunch, Todoist confirms 6% of customers' details were stolen in data breach (2026.11.25): https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
