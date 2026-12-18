# [Incident Record] Minda (민다) (Korean guesthouse and tour booking platform)

> Summary: Travelers' and partners' names, phone numbers and emails; scale undisclosed. Abnormal external access; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-MINDA |
| Target | Minda (Korean guesthouse and tour booking platform) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.27 |
| Type | Abnormal external access (path undisclosed) |
| Damage | Travelers' and partners' names, phone numbers and emails; scale undisclosed |
| Cause | Abnormal external access; intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.20: The company confirmed that personal data of some travelers and accommodation/travel product partners had been leaked through "abnormal external access". [Official]
- 11.27: A website notice disclosed the leak of names, nicknames, phone numbers, emails, user IDs, sign-up dates and last login dates, and stated that access had been blocked, relevant authorities notified, and individuals notified by email and text message. [Reported]
- 12.1: The number of people affected was not disclosed. [Reported]

## 2. Attack Techniques

- The company only described "abnormal external access" and did not disclose the intrusion path or vulnerability. [Official] ([Dailysecu (데일리시큐), Travel platform Minda leaks travelers' and partners' personal data… names, phone numbers, etc. exposed (2026.12.1)](https://www.dailysecu.com/news/articleView.html?idxno=209865))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu 12.1 article

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check authorization checks in member/partner lookup APIs and access logs of administrator and partner accounts.
- **Cause undisclosed:** In case impersonators who know booking details lure victims into external payments, repeatedly advise victims to use only official payment channels.

## References

- Dailysecu, Travel platform Minda leaks travelers' and partners' personal data… names, phone numbers, etc. exposed (2026.12.1): https://www.dailysecu.com/news/articleView.html?idxno=209865

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
