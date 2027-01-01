# [Incident Record] Seibu Prince Hotels Worldwide (outsourced booking system, Japan)

> Summary: About 1,800 bookings incl. passport and masked card numbers; Korean guests notified. Third party accessed the booking lookup function of a vendor system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-SEIBU-PRINCE-BOOKING |
| Target | Seibu Prince Hotels Worldwide (outsourced booking system, Japan) |
| Category | Overseas |
| Occurred | 12.5–12.11 |
| Disclosed | 12.17 |
| Type | Unauthorized access to vendor booking system |
| Damage | About 1,800 bookings incl. passport and masked card numbers; Korean guests notified |
| Cause | Third party accessed the booking lookup function of a vendor system |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.5–12.11 (US time): A third party accessed the booking lookup function of a vendor system. [Official]
- 12.17: KISA was told. A Korean notice followed on 12.18. [Official]
- It is a different system from the earlier leak of 2.86 million members (INC-2026-1207-SEIBU-PRINCE-CLUB). [Official]

## 2. Attack Techniques

- The vendor fixed a security problem in the lookup function and blocked the IPs. The vendor and flaw type are undisclosed. [Official] ([Seibu Prince Hotels Worldwide notice in Korean (2026.12.18, PDF)](https://d18slle4wlf9ku.cloudfront.net/seibuprince.com-1509694152/cms/pressroom/20261218_ko.pdf))
- Where we looked: Seibu Prince notice in Korean, GlobalE.

## 3. Prevention Checkpoints

- **Booking vendors:** Do not show passport or card data on a booking number alone.
- **Guests:** Warn them about payment requests that quote real bookings.

## References

- Seibu Prince Hotels Worldwide notice in Korean (2026.12.18, PDF): https://d18slle4wlf9ku.cloudfront.net/seibuprince.com-1509694152/cms/pressroom/20261218_ko.pdf
- GlobalE, Seibu Prince Hotels booking vendor breached (2026.12.23): https://www.globale.co.kr/news/articleView.html?idxno=42444

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 5, Appendix C
