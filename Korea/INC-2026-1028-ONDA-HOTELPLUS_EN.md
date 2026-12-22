# [Incident Record] ONDA (온다) (HotelPlus booking management API)

> Summary: Bookers' names, mobile numbers, booking numbers and lodging information; scale undisclosed. Abnormal external access to the booking management API to look up booking information.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1028-ONDA-HOTELPLUS |
| Target | ONDA (HotelPlus booking management API) |
| Category | Domestic |
| Occurred | 10.12 |
| Disclosed | 10.28 |
| Type | Unauthorized API lookup |
| Damage | Bookers' names, mobile numbers, booking numbers and lodging information; scale undisclosed |
| Cause | Abnormal external access to the booking management API to look up booking information |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.12: On October 12–13, abnormal external access occurred on the booking management API of the hotel management app HotelPlus (호텔플러스), and booking information was looked up without authorization. [Reported]
- 10.28: ONDA announced the items that may have leaked (name, mobile phone number, booking number and status, lodging information). The lead list recorded the first notice as 10.16, but the original could not be confirmed. [Reported]

## 2. Attack Techniques

- HotelPlus's booking management API was abnormally accessed from outside and booking information was looked up without authorization. [Reported] ([Electronic Times (전자신문), After Nol, now MyRealTrip… string of personal data leaks at travel and lodging platforms (2026.10.29)](https://www.etnews.com/20261029000307))

## 3. Prevention Checkpoints

- **Booking management API:** Verify on the server the ownership relation between the caller (property/partner) and the looked-up booking, and narrow API key scope to the property level. (based on inferred path)
- **API gateway:** Detect and block abnormal calls with thresholds, such as bulk lookups from a single key or IP and sequential-number lookups.
- **Response data:** Mask unnecessary personal data such as mobile phone numbers in booking lookup responses to reduce exposure.

## References

- Electronic Times, After Nol, now MyRealTrip… string of personal data leaks at travel and lodging platforms (2026.10.29): https://www.etnews.com/20261029000307

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
