# [Incident Record] ZoomZoomTour (줌줌투어) (travel booking platform)

> Summary: Customer and guide contact details, orders, companion information; scale undisclosed. A registered member viewed others' data through a service feature vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1106-ZOOMZOOMTOUR |
| Target | ZoomZoomTour (travel booking platform) |
| Category | Domestic |
| Occurred | 11.4 |
| Disclosed | 11.6 |
| Type | Web vulnerability |
| Damage | Customer and guide contact details, orders, companion information; scale undisclosed |
| Cause | A registered member viewed others' data through a service feature vulnerability |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.4: From around 3:30 p.m., the attacker signed up as a member and used a vulnerability in some service features to view other customers' and guides' data; unrequested cancellation requests were even submitted for some orders (restored the same day). [Official]
- 11.6: In a notice under the CEO's name, the company said customers' names, emails, phone numbers, companion information, order information, some voucher files and support chats, guide contact details, etc. were leaked (including possible leakage), and that it reported to KISA and the Personal Information Protection Commission. [Official]
- 11.6: In the same notice, it separately said that due to a development error on the review page, booking information linked to reviews from 2024.11.6–2026.11.4 was included in the page data and viewable externally. [Official]
- 11.10: Dailysecu reported that the total number of affected people was not disclosed. The company said resident registration numbers, passport numbers, card and account numbers and passwords were not leaked. [Reported]

## 2. Attack Techniques

- The attacker signed up as a member and then exploited a security vulnerability in some service features to view other customers' and guides' data. [Official] ([Dailysecu, ZoomZoomTour leaks personal data through hacking and development error… travel itineraries and companion info exposed (2026.11.10)](https://www.dailysecu.com/news/articleView.html?idxno=209422))
- Voucher files were provided via temporary links valid for 15 minutes, and some customers' vouchers and support chats were leaked (possibly). [Official] ([Dailysecu, ZoomZoomTour leaks personal data through hacking and development error… travel itineraries and companion info exposed (2026.11.10)](https://www.dailysecu.com/news/articleView.html?idxno=209422))
- On the day it became aware, the company blocked the attacker's access and leak path and locked the account used in the attack. [Official] ([Dailysecu, ZoomZoomTour leaks personal data through hacking and development error… travel itineraries and companion info exposed (2026.11.10)](https://www.dailysecu.com/news/articleView.html?idxno=209422))

## 3. Prevention Checkpoints

- **Booking/support/voucher API:** Verify on the server, per object, that the order or support chat belongs to the requesting member (IDOR review), and block state-changing functions such as cancellation requests by the same standard.
- **Anomalous query detection:** Set per-account query thresholds so that a newly registered account consecutively querying others' order numbers or vouchers in a short time triggers an alert/block. (based on inferred path)
- **Public page responses:** Manage response fields with an allowlist so that personal data not used on screen is not carried in the API/SSR data of public, no-login pages such as reviews.

## References

- Dailysecu, ZoomZoomTour leaks personal data through hacking and development error… travel itineraries and companion info exposed (2026.11.10): https://www.dailysecu.com/news/articleView.html?idxno=209422

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
