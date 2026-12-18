# [Incident Record] Gabia (가비아)

> Summary: 2,998 customers; names, user IDs, emails, mobile numbers. Access to internal systems due to insufficient validation of external requests in some web service functions.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0923-GABIA |
| Target | Gabia |
| Category | Domestic |
| Occurred | 9.21 |
| Disclosed | 9.23 |
| Type | Web service intrusion |
| Damage | 2,998 customers; names, user IDs, emails, mobile numbers |
| Cause | Access to internal systems due to insufficient validation of external requests in some web service functions |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Access to internal systems due to insufficient validation of external requests in some web service functions
- Around 11:45 on 9.21 an external attacker accessed internal systems; detected about 1 hour 20 minutes later [Reported]
- Attack path and related accounts blocked; reported to KISA and the PIPC [Official]
- As of 10.2 the leak point and final scale were not determined; no breach of customer servers or cloud confirmed [Reported]

## 2. Attack Techniques

- Gabia said the breach was limited to internal business systems. [Official] ([Money Today Broadcasting (머니투데이방송), Gabia hack still a 'mystery' after ten days (2026.10.2)](https://news.mtn.co.kr/news-detail/2026100115531716064))
- As of October 2, no password leak had been confirmed. [Reported] ([Money Today Broadcasting, Gabia hack still a 'mystery' after ten days (2026.10.2)](https://news.mtn.co.kr/news-detail/2026100115531716064))

## 3. Prevention Checkpoints

- **External request functions:** Prevent web functions that accept external requests from calling internal systems.
- **Internal business systems:** Separate access from web service servers to internal business systems.

## References

- Money Today Broadcasting (MTN), Personal data of 2,998 Gabia customers leaked (2026.9.23): https://news.mtn.co.kr/news-detail/2026092316480868713
- Money Today Broadcasting (MTN), Gabia hack still a 'mystery' after ten days (2026.10.2): https://news.mtn.co.kr/news-detail/2026100115531716064

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
