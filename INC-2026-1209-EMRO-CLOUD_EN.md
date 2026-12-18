# [Incident Record] Emro (Emro Cloud operations portal)

> Summary: Signs of leak of suppliers' corporate and business registration numbers and text message history; five-day outage. An outsider signed up to the operations portal and gained access.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1209-EMRO-CLOUD |
| Target | Emro (엠로) (Emro Cloud (엠로클라우드) operations portal) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.9 |
| Type | Web vulnerability (sign-up abuse) |
| Damage | Signs of leak of suppliers' corporate and business registration numbers and text message history; five-day outage |
| Cause | An outsider signed up to the operations portal and gained access |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.8: The company confirmed and blocked a record of someone maliciously signing up from outside to access the Emro Cloud operations portal. [Reported]
- 12.9: It posted a 'Notice and apology regarding possible personal data leak' on the Emro Cloud domain and took it down after recovery was completed. Signs were found of a leak of supplier IDs, corporate registration numbers, business registration numbers, representative names and text message lookup history (sender and recipient numbers, official letter contents, etc.). [Reported]
- 12.10–12.14: The service was fully suspended (12.10 12:00 – 12.14 9:00) for system inspection and security hardening; new sign-ups were restricted, portal access control was strengthened and a report was made to KISA. [Reported]

## 2. Attack Techniques

- There are signs that an outsider accessed the Emro Cloud operations portal by signing up as a member and queried supplier data and text message lookup history. [Reported] ([Boannews (보안뉴스), [Exclusive] Emro Cloud: signs of supplier data leak from hacking... "Operations suspended for five days" (2026.12.14)](https://www.boannews.com/news/articleView.html?idxno=147994))
- The company responded by strengthening operations portal access control, strengthening security of the text notification service and temporarily restricting new sign-ups. [Reported] ([Boannews, [Exclusive] Emro Cloud: signs of supplier data leak from hacking... "Operations suspended for five days" (2026.12.14)](https://www.boannews.com/news/articleView.html?idxno=147994))

## 3. Prevention Checkpoints

- **Operations portal:** Put in a sign-up approval process and role-based authorization checks so self-registered accounts cannot reach operational data.
- **Catch it earlier:** It is advisable to detect bulk queries and text history lookups by newly registered accounts as anomalous behavior and receive alerts.
- **Reduce damage:** Expose only the minimum items per screen for operational data such as text lookup history, and keep a lookup history.

## References

- Boannews, [Exclusive] Emro Cloud: signs of supplier data leak from hacking... "Operations suspended for five days" (2026.12.14): https://www.boannews.com/news/articleView.html?idxno=147994

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
