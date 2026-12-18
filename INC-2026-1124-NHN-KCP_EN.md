# [Incident Record] NHN KCP

> Summary: 160 sales slips, orderer names and cash receipt numbers (masked). Other people's slips looked up by changing conditions on a customer-facing lookup page.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-NHN-KCP |
| Target | NHN KCP |
| Category | Domestic |
| Occurred | 11.17 |
| Disclosed | 11.24 |
| Type | Abnormal lookups on a lookup service |
| Damage | 160 sales slips, orderer names and cash receipt numbers (masked) |
| Cause | Other people's slips looked up by changing conditions on a customer-facing lookup page |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Other people's slips looked up by changing conditions on a customer-facing lookup page
- On the afternoon of 11.17, an outsider looked up 160 sales slips on the customer-facing lookup page [Reported]
- Orderer names (middle masked) and cash receipt identification numbers (last 5 digits masked) [Official]
- Reported to the FSS, KISA and the PIPC; all affected people notified individually [Official]
- Not confirmed: Whether it is among the 40 companies cited by the Financial Services Commission is unknown because company names were not disclosed.

## 2. Attack Techniques

- The company said it blocked the 'bypass access path' along with the attack IPs. [Official] ([Digital Today (디지털투데이), Three PG firms including NHN KCP and Welcome Payments hit by leaks (2026.11.24)](https://www.digitaltoday.co.kr/en/view/130227/nhn-kcp-welcomepayments-three-pg-firms-data-leak-financial-authorities-urgent-checks))
- It checked all services for the same type of vulnerability and disabled the function. [Official] ([Digital Today, Three PG firms including NHN KCP and Welcome Payments hit by leaks (2026.11.24)](https://www.digitaltoday.co.kr/en/view/130227/nhn-kcp-welcomepayments-three-pg-firms-data-leak-financial-authorities-urgent-checks))
- It strengthened security across externally accessible pages. [Official] ([Digital Today, Three PG firms including NHN KCP and Welcome Payments hit by leaks (2026.11.24)](https://www.digitaltoday.co.kr/en/view/130227/nhn-kcp-welcomepayments-three-pg-firms-data-leak-financial-authorities-urgent-checks))
- On November 23, the Financial Services Commission required PG companies to check merchant account authentication and legacy systems. [Reported] ([Electronic Times (전자신문), NHN KCP, KIS Information & Communication and Welcome Payments also breached (2026.11.24)](https://www.etnews.com/20261124000100))

## 3. Prevention Checkpoints

- **Slip lookup page:** Check on the server the ownership relation between the requester and the looked-up slip. (based on inferred path)
- **Bypass paths:** Make other entry paths to the same lookup function go through the same checks.
- **Slip lookup volume:** Detect consecutive lookups of other people's slips from one IP.

## References

- Newsway (뉴스웨이), Payment infrastructure companies also breached… Welcome Payments, NHN KCP, KIS Information & Communication (2026.11.24): https://newsway.co.kr/news/view?ud=2026112414133784575
- Electronic Times, [Exclusive] NHN KCP, KIS Information & Communication and Welcome Payments also breached (2026.11.24): https://www.etnews.com/20261124000100
- Digital Today, Three PG firms including NHN KCP and Welcome Payments hit by leaks (2026.11.24): https://www.digitaltoday.co.kr/en/view/130227/nhn-kcp-welcomepayments-three-pg-firms-data-leak-financial-authorities-urgent-checks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
