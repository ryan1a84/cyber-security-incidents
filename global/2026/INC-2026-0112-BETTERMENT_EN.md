# [Incident Record] Betterment (USA)

> Summary: Customer contact details and dates of birth leaked, impersonating crypto scam notification sent. Social engineering targeting an external platform.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0112-BETTERMENT |
| Target | Betterment (USA) |
| Category | Overseas |
| Occurred | 1.9 |
| Disclosed | 1.12 |
| Type | Data leak |
| Damage | Customer names, contact details and dates of birth leaked; crypto scam notification sent |
| Cause | Access to an external marketing/operations platform via social engineering |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US robo-advisor Betterment said that on January 9 a social engineering attack breached an external platform used for marketing and operations, leaking customer information, and a fake crypto investment notification was sent to some customers [Official]. It did not disclose the number of affected customers.

## 2. Attack Techniques

- On January 9 a social engineering attack targeting a 'third-party platform' used for marketing and operations led to access being granted to some systems. [Official] ([TechCrunch, Fintech firm Betterment confirms data breach after hackers send fake crypto scam notification to users (2026.1)](https://techcrunch.com/2026/01/12/fintech-firm-betterment-confirms-data-breach-after-hackers-send-fake-crypto-scam-notification-to-users/))
- Through this path the attacker sent customers a scam notification saying 'send USD 10,000 and we will triple your crypto'. [Reported] ([TechCrunch, Fintech firm Betterment confirms data breach after hackers send fake crypto scam notification to users (2026.1)](https://techcrunch.com/2026/01/12/fintech-firm-betterment-confirms-data-breach-after-hackers-send-fake-crypto-scam-notification-to-users/))
- Exposed information was name, email, postal address, phone number and date of birth; the company said there was no account access or login credential leak. [Official] ([TechCrunch, Fintech firm Betterment confirms data breach after hackers send fake crypto scam notification to users (2026.1)](https://techcrunch.com/2026/01/12/fintech-firm-betterment-confirms-data-breach-after-hackers-send-fake-crypto-scam-notification-to-users/))
- It detected and cut off access the same day, but did not disclose the number of affected customers or the specific method. [Reported] ([TechCrunch, Fintech firm Betterment confirms data breach after hackers send fake crypto scam notification to users (2026.1)](https://techcrunch.com/2026/01/12/fintech-firm-betterment-confirms-data-breach-after-hackers-send-fake-crypto-scam-notification-to-users/))

## 3. Prevention Checkpoints

- **External marketing platform accounts:** Apply phishing-resistant MFA (FIDO2) to SaaS accounts with permission to send to customers. (based on inferred path)
- **Bulk send controls:** Require two-person approval and pre-send content review for push notifications and emails to all customers.
- **Impersonation response:** Prepare a procedure to immediately tell customers through official channels to ignore scam notifications.

## References

- TechCrunch, Fintech firm Betterment confirms data breach after hackers send fake crypto scam notification to users (2026.1): https://techcrunch.com/2026/01/12/fintech-firm-betterment-confirms-data-breach-after-hackers-send-fake-crypto-scam-notification-to-users/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
