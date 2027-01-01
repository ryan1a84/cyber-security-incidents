# [Incident Record] KFC Japan (official app members, Japan)

> Summary: Up to ~17.45 million app members possibly leaked, incl. KFC Card PINs. External cloud analytics service accessed and data extracted.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-KFC-JAPAN |
| Target | KFC Japan (official app members, Japan) |
| Category | Overseas |
| Occurred | 12.18 |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | Up to ~17.45 million app members possibly leaked, incl. KFC Card PINs |
| Cause | External cloud analytics service accessed and data extracted |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- An external cloud analytics service used by KFC Japan was accessed on December 18, and the company found on the 19th that data had been extracted. [Official]
- Up to about 17.45 million app members are in scope: member numbers, names, phone numbers, birth dates, and prepaid KFC Card numbers with PINs. This is not a confirmed leak count. [Official]
- Credit card numbers and app passwords are not stored, and the access route has been cut off. [Official]

## 2. Attack Techniques

- Data was extracted from the external analytics service holding pooled customer data, not from the app or store systems. [Official] ([KFC Japan, notice on possible personal data leak from unauthorized access (2026.12)](https://japan.kfc.co.jp/news_release/8208))
- The intrusion method and vulnerability type are undisclosed. [Official] ([KFC Japan, notice on possible personal data leak from unauthorized access (2026.12)](https://japan.kfc.co.jp/news_release/8208))
- Where we looked: KFC Japan notice, NHK, ITmedia.

## 3. Prevention Checkpoints

- **Trim analytics data:** Send only pseudonymized values to external analytics, without names, phone numbers or card PINs.
- **Cloud access:** Require MFA and IP limits on analytics accounts and alert on bulk extraction. (based on inferred path)

## References

- KFC Japan, notice on possible personal data leak from unauthorized access (2026.12.23): https://japan.kfc.co.jp/news_release/8208

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
