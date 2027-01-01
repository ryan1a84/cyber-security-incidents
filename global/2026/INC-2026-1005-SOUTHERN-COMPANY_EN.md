# [Incident Record] Southern Company (power utility, United States)

> Summary: Account information of about 400,000 customers of power subsidiaries in Georgia, Alabama, and Mississippi viewed. Via the customer portal, method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1005-SOUTHERN-COMPANY |
| Target | Southern Company (power utility, United States) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.5 |
| Type | Data leak |
| Damage | Some information of about 400,000 customer portal accounts viewed |
| Cause | Unauthorized viewing on the online customer portal, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US power utility Southern Company said an outsider viewed some account information on its online customer portal [Official].
- About 400,000 customers were affected, of whom about 100,000 are Alabama Power customers [Official].
- It blocked the access immediately, said there is no ongoing unauthorized access, and is providing credit monitoring to affected customers [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- It said only that 'limited account information' was viewed and did not disclose the intrusion method. [Reported] ([WVTM 13, Southern Company detects unauthorized access to customer accounts (2026.10.5)](https://www.wvtm13.com/article/southern-company-detects-unauthorized-access-to-customer-accounts/74038513))
- Where we looked: WVTM 13 report citing a company spokesperson.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Detect bulk login and lookup attempts against the customer portal (credential stuffing, etc.) grouped by account and IP.
- **Portal accounts:** Add additional authentication to customer portal login and limits on abnormal lookup volume.

## References

- WVTM 13, Southern Company detects unauthorized access to customer accounts (2026.10.5): https://www.wvtm13.com/article/southern-company-detects-unauthorized-access-to-customer-accounts/74038513

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
