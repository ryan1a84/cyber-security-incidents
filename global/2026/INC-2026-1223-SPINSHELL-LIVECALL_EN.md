# [Incident Record] Spinshell (online consultation tool LiveCall; users incl. Edogawa Ward and Kyoto Shinkin Bank, Japan)

> Summary: Kyoto Shinkin Bank 15,152 records incl. account numbers; Edogawa Ward count pending. Unauthorized access through a flaw in some LiveCall functions.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-SPINSHELL-LIVECALL |
| Target | Spinshell (online consultation tool LiveCall; users incl. Edogawa Ward and Kyoto Shinkin Bank, Japan) |
| Category | Overseas |
| Occurred | 12.16 |
| Disclosed | 12.23 |
| Type | Supply chain |
| Damage | Kyoto Shinkin Bank 15,152 records incl. account numbers; Edogawa Ward count pending |
| Cause | Unauthorized access through a flaw in some LiveCall functions |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.16, 21:02: Abnormal access was detected. It was blocked at 21:21 and the flaw was fixed early the next day. [Official]
- 12.23: Kyoto Shinkin Bank announced a leak of 15,152 branch booking and consultation records. [Reported]
- 12.28: Edogawa Ward, Tokyo, reported a leak of booking data for online consultations from 2024.9 to 2026.3. The contract ended in March, but the data remained. [Official]
- The exam school LEC also reported a leak. Video, audio and passwords are not included. [Reported]

## 2. Attack Techniques

- Some functions were accessed without permission. The flaw type was not given. [Official] ([Spinshell, Apology and report on LiveCall leak (2026.12.24)](https://livecall.jp/post/news/20261224/))
- Where we looked: Spinshell notice, Edogawa Ward release, mediadogs.

## 3. Prevention Checkpoints

- **Contract end:** Get a deletion certificate for user data when a service ends.
- **Booking forms:** Do not ask for values such as account numbers in booking forms.

## References

- Spinshell, Apology and report on LiveCall leak (2026.12.24): https://livecall.jp/post/news/20261224/
- Edogawa Ward, Data leak at a former external service provider (2026.12.28): https://www.city.edogawa.tokyo.jp/e004/kuseijoho/kohokocho/press/2026/12/1228.html
- mediadogs, Kyoto Shinkin Bank leaks 15,152 records (2026.12.23): https://mediadogs.jp/2026/12/23/kyoto-shinkin-livecall-data-leak/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
