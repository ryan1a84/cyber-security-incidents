# [Incident Record] eBroadcasting (이브로드캐스팅) (Sampro TV (삼프로TV) app, 2nd)

> Summary: Name, email, mobile number, profile, etc., scale undisclosed. External attacker looked up other members' data without authorization through the app and other systems.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-SAMPRO-TV-2 |
| Target | eBroadcasting (Sampro TV app, 2nd) |
| Category | Domestic |
| Occurred | 11.10 |
| Disclosed | 11.27 |
| Type | Unauthorized member data lookup via app |
| Damage | Name, email, mobile number, profile, etc., scale undisclosed |
| Cause | External attacker looked up other members' data without authorization through the app and other systems |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.10: Around this time, an external attacker looked up other members' data without authorization through the app and other systems. [Reported]
- 11.25: The breach was confirmed about half a month after the unauthorized access. [Reported]
- 11.27: A member apology announced that name, email, mobile number, profile, etc. were leaked and said it reported to PIPC and KISA. Card and account numbers and sensitive data were excluded, and the scale was not disclosed. [Official]

## 2. Attack Techniques

- The company said an external attacker looked up other members' data without authorization through the application and other systems, and did not disclose the attack path or whether the same vulnerability as in August was reused. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Sampro TV operator leaks personal data again after three months… confirmed half a month after unauthorized access (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209826))
- As measures, it said it replaced the token signing key used to verify login state, deleted the accounts used in the attack, blocked sign-ups without completed email verification, and applied web firewall and IP blocking. [Reported] ([Dailysecu, [Exclusive] Sampro TV operator leaks personal data again after three months… confirmed half a month after unauthorized access (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209826))
- It said it is strengthening abnormal lookup detection/blocking and introducing real-time alerts on authentication errors. [Reported] ([Dailysecu, [Exclusive] Sampro TV operator leaks personal data again after three months… confirmed half a month after unauthorized access (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209826))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu 11.29 exclusive article

## 3. Prevention Checkpoints

- **Cause undisclosed:** Keep the token signing key in a key management system outside code and config files and rotate it regularly, and have app APIs verify on the server that the token's member matches the lookup target. (based on inferred path)
- **Cause undisclosed:** Catch with real-time alerts the pattern of newly registered accounts looking up many members in a short time, cutting the half-month detection time. (based on inferred path)

## References

- Dailysecu, [Exclusive] Sampro TV operator leaks personal data again after three months… confirmed half a month after unauthorized access (2026.11.29): https://www.dailysecu.com/news/articleView.html?idxno=209826

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
