# [Incident Record] GoGoVan Korea (고고밴코리아) (corporate logistics platform GoGoX)

> Summary: About 1,000 records of client company contact persons (name, contact details, affiliation). An API was called with a self-registered business account to view other companies' contact person data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1126-GOGOX |
| Target | GoGoVan Korea (corporate logistics platform GoGoX) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.26 |
| Type | Missing API authorization check |
| Damage | About 1,000 records of client company contact persons (name, contact details, affiliation) |
| Cause | An API was called with a self-registered business account to view other companies' contact person data |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.23: It confirmed that an outsider created a business account on the B2B platform via self-registration and then accessed other client companies' contact person data through the API. [Reported]
- 11.26: In a website notice, it announced the leak of about 1,000 records of contact persons' names, emails, mobile phone numbers, company names and branch information. The deduplicated number of victims and number of client companies were not disclosed; it said it planned to report to the PIPC, KISA and investigative authorities. [Reported]

## 2. Attack Techniques

- An outsider created a business account via self-registration, then used the API to view other client companies' contact person data beyond its own affiliation scope. [Reported] ([Dailysecu, About 1,000 records of client contact person data leaked from GoGoX corporate logistics platform (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209824))
- The company said it blocked the account and access IP, revoked API access keys, and remediated the self-registration process and access control vulnerability. [Reported] ([Dailysecu, About 1,000 records of client contact person data leaked from GoGoX corporate logistics platform (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209824))

## 3. Prevention Checkpoints

- **Business API:** For every query request, verify on the server that the calling account's company matches the target record's company (object-level authorization check, IDOR prevention).
- **Detection:** Alert when a newly registered account queries records outside its own company or makes bulk calls.
- **Damage reduction:** Block API key issuance and contact person queries for self-registered business accounts until business verification.

## References

- Dailysecu, About 1,000 records of client contact person data leaked from GoGoX corporate logistics platform (2026.11.29): https://www.dailysecu.com/news/articleView.html?idxno=209824

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
