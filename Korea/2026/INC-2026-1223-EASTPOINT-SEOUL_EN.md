# [Incident Record] EastPoint:Seoul 2026 (이스트포인트) (event portal, run by Hashed Ventures)

> Summary: Nine items incl. attendees’ names, contacts, employers and meeting messages; scale undisclosed. Unauthorized access to the event system; access tokens leaked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-EASTPOINT-SEOUL |
| Target | EastPoint:Seoul 2026 (이스트포인트) (event portal, run by Hashed Ventures) |
| Category | Domestic |
| Occurred | 12.22 |
| Disclosed | 12.23 |
| Type | Unauthorized access |
| Damage | Nine items incl. attendees’ names, contacts, employers and meeting messages; scale undisclosed |
| Cause | Unauthorized access to the event system; access tokens leaked |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.22, 07:58 to 08:37: Part of the event data was taken. It was noticed about 15:00 that day. [Reported]
- Reported to KISA on 12.23 and the PIPC on 12.24. Individual emails went out on 12.25. [Reported]
- Passwords and financial data did not leak. [Reported]

## 2. Attack Techniques

- The organizer revoked every leaked access token. How they leaked is undisclosed. [Reported] ([Naeoe Gyeongje TV, EastPoint 2026 portal chats leaked (2026.12.28)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029835))
- Whether tokens were used to get in or leaked afterwards is not confirmed. [Inferred] ([Naeoe Gyeongje TV, EastPoint 2026 portal chats leaked (2026.12.28)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029835))
- Where we looked: Naeoe Gyeongje TV (citing the organizer notice).

## 3. Prevention Checkpoints

- **Event systems:** Revoke tokens and delete attendee messages once the event ends.
- **Attendees:** Ignore wallet-connect or transfer requests posing as the organizer.

## References

- Naeoe Gyeongje TV, EastPoint 2026 portal chats leaked (2026.12.28): https://www.nbntv.co.kr/news/articleView.html?idxno=4029835

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
