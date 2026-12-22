# [Incident Record] Liveanywhere (리브애니웨어) (month-long stay / short-term rental booking platform)

> Summary: Some customer data leaked or changed, scale undisclosed. Unauthorized access by an outside third party to some service APIs.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-LIVEANYWHERE |
| Target | Liveanywhere (month-long stay / short-term rental booking platform) |
| Category | Domestic |
| Occurred | 11.11 |
| Disclosed | 11.13 |
| Type | Unauthorized API access |
| Damage | Some customer data leaked or changed, scale undisclosed |
| Cause | Unauthorized access by an outside third party to some service APIs |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.11: Between early morning on the 11th and early morning on the 12th, an unauthorized outside third party accessed some service APIs; the company first learned of it on the 11th. [Reported]
- 11.13: In a notice titled 'Notice and apology regarding personal data leak incident', it announced that some customer data had been leaked or changed. It explained that passwords were not among the possibly leaked items. [Reported]
- 11.16: It was reported that it blocked the abnormal query path and payments with registered cards, reported to the relevant authorities, and individually notified affected customers of the items involved. [Reported]

## 2. Attack Techniques

- An unauthorized outside third party made unauthorized access to some Liveanywhere service APIs and extracted or changed customer data. [Reported] ([Digital Daily (디지털데일리), [Exclusive] Month-long stay platform also breached… Liveanywhere leaks customer data (2026.11.16)](https://www.ddaily.co.kr/page/view/2026111609061088850))
- The company said it strengthened the authentication procedure for the function and reviewed all similar functions, deleting or fixing them. [Reported] ([Digital Daily, [Exclusive] Month-long stay platform also breached… Liveanywhere leaks customer data (2026.11.16)](https://www.ddaily.co.kr/page/view/2026111609061088850))
- It explained that blocking registered card payments does not mean the card data itself was leaked. [Reported] ([Digital Daily, [Exclusive] Month-long stay platform also breached… Liveanywhere leaks customer data (2026.11.16)](https://www.ddaily.co.kr/page/view/2026111609061088850))

## 3. Prevention Checkpoints

- **API:** For each customer data query/update API, verify on the server that the requesting account and target account are the same (check for missing object-level authorization, IDOR). (based on inferred path)
- **Detection:** Catch and block in real time requests where one source queries/updates data of many customers in succession.
- **Reduce damage:** For accounts whose data was changed, restore refund accounts, payment cards and contact details to their original values and get customer confirmation.

## References

- Digital Daily, [Exclusive] Month-long stay platform also breached… Liveanywhere leaks customer data (2026.11.16): https://www.ddaily.co.kr/page/view/2026111609061088850

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
