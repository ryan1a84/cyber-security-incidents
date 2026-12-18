# [Incident Record] Revolve (fashion e-commerce, USA)

> Summary: Card numbers taken by automated means from customer accounts that stored payment information. 127,000 people in Texas alone.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1029-REVOLVE |
| Target | Revolve (fashion e-commerce, USA) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.29 |
| Type | Data leak |
| Damage | Stored card numbers and expiry dates leaked, 127,000 people in Texas |
| Cause | Accounts with stored payment information queried by automated means |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Fashion retailer Revolve disclosed the theft of payment card information in an SEC 8-K [Official].
- Names, contact details, card numbers and expiry dates were leaked; 127,200 people in Texas and 1,328 in Vermont were reported. The total scale was not disclosed [Official].
- The company expected no operational disruption or major financial impact [Official].

## 2. Attack Techniques

- Initial investigation found that the attacker used 'automated means' to take data from customer accounts that had stored payment information. [Official] ([The Record, Fashion retailer Revolve says hackers stole payment card information (2026.10.30)](https://therecord.media/resolve-fashion-retailer-data-breach-payment-cards))
- The company did not disclose the timing of the attack or the nature of the automated means (whether credential stuffing, etc.). [Reported] ([The Record, Fashion retailer Revolve says hackers stole payment card information (2026.10.30)](https://therecord.media/resolve-fashion-retailer-data-breach-payment-cards))

## 3. Prevention Checkpoints

- **Customer login:** Block automated logins (credential stuffing) with bot detection and login attempt limits. (based on inferred path)
- **Stored cards:** Do not return full card numbers on stored-card screens; use tokens only.
- **Catch it earlier:** Raise an alert when payment information lookups across many accounts spike.

## References

- The Record, Fashion retailer Revolve says hackers stole payment card information (2026.10.30): https://therecord.media/resolve-fashion-retailer-data-breach-payment-cards

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
