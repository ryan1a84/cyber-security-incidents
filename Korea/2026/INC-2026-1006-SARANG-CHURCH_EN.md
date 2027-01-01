# [Incident Record] SaRang Community Church (사랑의교회) (Groupware, ERP)

> Summary: Data on about 89,000 congregants and 286 staff records (security firm analysis). Groupware accessed with previously stolen account, then admin privileges obtained via IDOR.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1006-SARANG-CHURCH |
| Target | SaRang Community Church (Groupware, ERP) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.6 |
| Type | Account takeover, privilege escalation |
| Damage | Data on about 89,000 congregants and 286 staff records (security firm analysis) |
| Cause | Groupware accessed with previously stolen account, then admin privileges obtained via IDOR |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.6: Threat intelligence firm Oasis Security (오아시스시큐리티) announced it had found, on an overseas attacker server, data on about 89,000 SaRang Community Church congregants and 286 staff records, plus names, contact details, bank account information, etc. from a system linked to the college ministry. [Reported]
- 10.7: The church said it had found signs of a possible personal data leak, reported to the relevant authorities, and was investigating through an emergency task force. [Reported]
- 10.6: Oasis Security viewed it as a chain attack using the same attacker infrastructure as the Yoido Full Gospel Church case (a MinIO admin account stolen from a US religious content platform). [Reported]

## 2. Attack Techniques

- The attacker accessed the groupware server with previously obtained account credentials. [Reported] ([ZDNet Korea (지디넷코리아), report on Oasis Security's analysis of hacking of two megachurches (title unconfirmed) (2026.10.6)](https://zdnet.co.kr/view?no=20261006215537))
- Through authentication/authorization flaws in SIMS and missing object-level authorization checks (IDOR), the attacker viewed other users' data and obtained an admin-level account. [Reported] ([ZDNet Korea, report on Oasis Security's analysis of hacking of two megachurches (title unconfirmed) (2026.10.6)](https://zdnet.co.kr/view?no=20261006215537))
- Through groupware SSO, the attacker moved to linked systems such as the SAP portal and ERP without logging in again. [Reported] ([Digital Daily (디지털데일리), Two megachurches also hit in chain hacking… "even congregant data and offering records stolen" (2026.10.7)](https://www.ddaily.co.kr/page/view/2026100707544149186))
- The collected data was analyzed as having been moved to external storage that reused a MinIO admin account stolen from a US religious content platform. [Reported] ([ZDNet Korea, report on Oasis Security's analysis of hacking of two megachurches (title unconfirmed) (2026.10.6)](https://zdnet.co.kr/view?no=20261006215537))

## 3. Prevention Checkpoints

- **Groupware/SIMS:** Verify on the server, for every query API, the ownership relationship between the requester and the target object to prevent IDOR, and review paths by which admin privileges are granted.
- **Accounts/SSO:** Apply two-factor authentication to groupware, and require separate re-authentication and anomalous login detection for core systems such as ERP and SAP reached via SSO.
- **Data:** Alert on bulk queries of congregant/bank account data and large transfers to external storage.

## References

- ZDNet Korea, report on Oasis Security's analysis of hacking of two megachurches (title unconfirmed) (2026.10.6): https://zdnet.co.kr/view?no=20261006215537
- Digital Daily, Two megachurches also hit in chain hacking… "even congregant data and offering records stolen" (2026.10.7): https://www.ddaily.co.kr/page/view/2026100707544149186
- SBS Biz, Signs of hacking at two large Seoul churches too… victims move toward lawsuits (2026.10.7): https://biz.sbs.co.kr/amp/article/20000338817

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
