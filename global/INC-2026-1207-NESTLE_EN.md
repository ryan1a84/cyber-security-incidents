# [Incident Record] Nestlé (food, Switzerland)

> Summary: Staff and partner directory with over 1 million email addresses. Unauthorized access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-NESTLE |
| Target | Nestlé (food, Switzerland) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.7 |
| Type | Data leak |
| Damage | Staff and partner directory with over 1 million email addresses |
| Cause | Unauthorized access; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- After saying on December 7 that it was investigating a possible cyberattack, Nestlé confirmed on December 10 unauthorized access to employee, consumer and vendor/partner data [Official].
- Two extortion groups each posted employee directory records that appear to be the same data [Claimed].
- Follow-up (12.22): More than 1 million email addresses were found in the leaked staff and partner directory, along with names, phone numbers and job titles [Reported].

## 2. Attack Techniques

- On December 10 it confirmed that hackers accessed some data without authorization, including employee, some consumer and vendor/partner data. It did not disclose the number of people or items and said business operations were not affected. [Official] ([SecurityWeek, Nestle Confirms Hackers Accessed Employee and Consumer Data (2026.12)](https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/))
- Emperador claimed 51GB and about 988,000 records and demanded USD 80 million, and The Cabal claimed it took 987,000 records from the Azure AD/Entra directory. [Claimed] ([SecurityWeek, Nestle Confirms Hackers Accessed Employee and Consumer Data (2026.12)](https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/))
- There is analysis that the same records appear in both groups' samples, indicating a common source. [Reported] ([SecurityWeek, Nestle Confirms Hackers Accessed Employee and Consumer Data (2026.12)](https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: SecurityWeek, Privacy Guides weekly roundup. [Reported] ([SecurityWeek, Nestle Confirms Hackers Accessed Employee and Consumer Data (2026.12)](https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review accounts and registered apps with permission to bulk query or export the Entra ID directory.
- **Preparing for directory leaks:** Assuming the employee directory has leaked, issue impersonation phishing warnings and re-verify MFA on admin accounts.

## References

- SecurityWeek, Nestle Confirms Hackers Accessed Employee and Consumer Data (2026.12.10): https://www.securityweek.com/nestle-confirms-hackers-accessed-employee-and-consumer-data/
- Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12.11): https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026
- SecurityWeek, 1 Million Email Addresses Exposed in Nestle Data Breach (2026.12.22): https://www.securityweek.com/1-million-email-addresses-exposed-in-nestle-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
