# [Incident Record] Omniconnect (옴니커넥트) (MindGaze psychometric platform)

> Summary: Some members' IDs and passwords, personality test and eye-tracking records. Illegal external access; intrusion path and vulnerability undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-OMNICONNECT |
| Target | Omniconnect (MindGaze psychometric platform) |
| Category | Domestic |
| Occurred | 12.1 |
| Disclosed | 12.4 |
| Type | Illegal external access |
| Damage | Some members' IDs and passwords, personality test and eye-tracking records |
| Cause | Illegal external access; intrusion path and vulnerability undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.1: Between the afternoon and the morning of the 2nd, an external attacker illegally accessed the system. [Reported]
- 12.2: The service was suspended right after the illegal access was confirmed in the morning. [Reported]
- 12.4: The company posted a leak notice and apology announcing the leak of some members' IDs, passwords and emails, order and payment information, and test participants' personality test results and eye-tracking test records, and said it had reported to the relevant authorities. [Official]

## 2. Attack Techniques

- The notice did not include the initial intrusion path, the vulnerability exploited, or whether the leaked passwords were encrypted. [Reported] ([Dailysecu (데일리시큐), Omniconnect hacked; MindGaze member passwords, personality test results and eye-tracking records leaked (2026.12.6)](https://www.dailysecu.com/news/articleView.html?idxno=209993))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check web/API and admin access paths, and verify the password storage method (one-way hash with salt).
- **Limiting damage:** Store sensitive data such as psychological test and eye-tracking records separately from member identifiers and minimize access rights.

## References

- Dailysecu, Omniconnect hacked; MindGaze member passwords, personality test results and eye-tracking records leaked (2026.12.6): https://www.dailysecu.com/news/articleView.html?idxno=209993

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
