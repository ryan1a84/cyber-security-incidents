# [Incident Record] Daou Technology (다우기술) (online store management Sabangnet)

> Summary: Ten order data items incl. recipient name, phone, address, invoice, product and amount; scale undisclosed. Order data downloaded with a stolen legacy API 1.0 key.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-DAOU-SABANGNET |
| Target | Daou Technology (다우기술) (online store management Sabangnet) |
| Category | Domestic |
| Occurred | 12.16 |
| Disclosed | 12.18 |
| Type | Theft of legacy API key |
| Damage | Ten order data items incl. recipient name, phone, address, invoice, product and amount; scale undisclosed |
| Cause | Order data downloaded with a stolen legacy API 1.0 key |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.16: Order data was downloaded without permission about 4:11 a.m. The company noticed about 30 hours later, about 10 a.m. on 12.17. [Reported]
- 12.18: The notice came out. Consumer data of many online stores was affected at once. [Reported]

## 2. Attack Techniques

- A key for legacy API 1.0 was stolen and used to download orders. The company retired the API. How the key leaked is undisclosed. [Reported] ([AlphaBiz, Three firms breached within a day (2026.12.19)](https://www.alphabiz.co.kr/news/articleView.html?idxno=204577))
- Where we looked: AlphaBiz, Today Leaked.

## 3. Prevention Checkpoints

- **Legacy APIs:** Set an end date for old API versions and revoke their keys together.
- **Sellers:** Reissue Sabangnet keys and warn customers of fake delivery or refund texts.

## References

- AlphaBiz, Three firms breached within a day (2026.12.19): https://www.alphabiz.co.kr/news/articleView.html?idxno=204577
- Today Leaked, Sabangnet entry (2026.12.18, private tracker): https://today-leaked.web.app/breach/sabangnet-2026-12/

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
