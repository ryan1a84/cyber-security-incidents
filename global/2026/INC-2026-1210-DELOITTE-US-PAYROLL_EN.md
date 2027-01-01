# [Incident Record] Deloitte US (payroll data, US)

> Summary: Payroll records of about 390,000 people: SSNs, bank accounts, corporate card numbers. Unauthorized access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-DELOITTE-US-PAYROLL |
| Target | Deloitte US (payroll data, US) |
| Category | Overseas |
| Occurred | Confirmed 9.21 |
| Disclosed | 12.10 |
| Type | Data leak |
| Damage | Payroll records of about 390,000 people: SSNs, bank accounts, corporate card numbers |
| Cause | Unauthorized access; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Deloitte US notified US employees of a payroll data leak on December 10 [Official].
- It said client data and systems were not affected and did not disclose the number of people affected [Official].
- Follow-up (12.18): Breach notification data puts the number affected at about 390,000 [Reported].

## 2. Attack Techniques

- The incident was confirmed on September 21; on November 12 the company determined data may have leaked, and on December 10 it sent notification emails. On December 11 it submitted a sample notice to the California Attorney General. [Official] ([SecurityWeek, Deloitte Notifies US Employees of Payroll Data Breach (2026.12)](https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/))
- There was unauthorized access to internal payroll-related data, which may include name, SSN, date of birth, financial account and routing numbers, corporate card numbers (excluding expiration date and CVC) and compensation information. [Official] ([SecurityWeek, Deloitte Notifies US Employees of Payroll Data Breach (2026.12)](https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/))
- The Gentlemen ransomware group claimed a hack of Deloitte in October, but its link to this case is unclear. [Reported] ([SecurityWeek, Deloitte Notifies US Employees of Payroll Data Breach (2026.12)](https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: SecurityWeek (citing Bloomberg and the California Attorney General notice). [Reported] ([SecurityWeek, Deloitte Notifies US Employees of Payroll Data Breach (2026.12)](https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing accounts and integration paths that can access payroll and HR data.
- **Notification delay:** It took 80 days from discovery to notification. Set a short deadline for impact assessment on data containing SSNs and bank accounts.

## References

- SecurityWeek, Deloitte Notifies US Employees of Payroll Data Breach (2026.12.14): https://www.securityweek.com/deloitte-notifies-us-employees-of-payroll-data-breach/
- SecurityWeek, In Other News: Deloitte Breach Affects 390k, Google's Gemini Titanium, Record Crypto Theft (2026.12.18): https://www.securityweek.com/in-other-news-deloitte-breach-affects-390k-googles-gemini-titanium-record-crypto-theft/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
