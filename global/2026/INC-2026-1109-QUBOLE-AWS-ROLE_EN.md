# [Incident Record] Abuse of Qubole's trusted AWS role (multiple customers, USA)

> Summary: AWS secrets and S3 data exfiltrated from multiple customers. Customer IAM roles assumed with Qubole AWS account credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-QUBOLE-AWS-ROLE |
| Target | Abuse of Qubole's trusted AWS role (multiple customers, USA) |
| Category | Overseas |
| Occurred | 10.14–10.26 |
| Disclosed | 11.9 |
| Type | Supply chain |
| Damage | AWS secrets and S3 data exfiltrated from multiple customers |
| Cause | Customer IAM roles assumed with Qubole AWS account credentials |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Wiz announced that an attacker abused the trusted access that data platform Qubole had into customers' AWS to breach multiple customers [Reported].
- The number of customers and the names of affected companies were not disclosed, and Qubole had not commented as of the article [Reported].

## 2. Attack Techniques

- The attacker called AssumeRole on customer IAM roles with credentials of a Qubole-owned AWS account, supplying a valid External ID in each request. [Reported] ([The Hacker News, Hackers Exploit Qubole's Trusted AWS Access to Breach Customer Accounts and Steal Data (2026.11)](https://thehackernews.com/2026/11/hackers-exploit-quboles-trusted-aws.html))
- The role remained active even for customers who no longer used Qubole. [Reported] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- Once inside, the attacker looked for keys in Lambda environment variables, Secrets Manager and Parameter Store, and in some cases copied entire S3 buckets. [Reported] ([The Hacker News, Hackers Exploit Qubole's Trusted AWS Access to Breach Customer Accounts and Steal Data (2026.11)](https://thehackernews.com/2026/11/hackers-exploit-quboles-trusted-aws.html))
- How the Qubole credentials were obtained has not been revealed. [Reported] ([The Hacker News, Hackers Exploit Qubole's Trusted AWS Access to Breach Customer Accounts and Steal Data (2026.11)](https://thehackernews.com/2026/11/hackers-exploit-quboles-trusted-aws.html))

## 3. Prevention Checkpoints

- **Vendor roles:** Find and delete cross-account IAM roles for SaaS vendors you no longer use.
- **Role conditions:** In trust policies, set conditions on a specific principal and source IP instead of the whole account.
- **Secrets:** Move keys kept in Lambda environment variables to Secrets Manager, and remove read permissions from vendor roles.

## References

- The Hacker News, Hackers Exploit Qubole's Trusted AWS Access to Breach Customer Accounts and Steal Data (2026.11.9): https://thehackernews.com/2026/11/hackers-exploit-quboles-trusted-aws.html
- BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11.12): https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
