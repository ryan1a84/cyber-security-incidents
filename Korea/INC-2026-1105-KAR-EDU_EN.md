# [Incident Record] Korea Association of Realtors (한국공인중개사협회) (training institute website server)

> Summary: Possible leak of member names, mobile numbers and dates of birth. Presumed abnormal external access to the training institute website server; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1105-KAR-EDU |
| Target | Korea Association of Realtors (training institute website server) |
| Category | Domestic |
| Occurred | 10.30 |
| Disclosed | 11.5 |
| Type | Server breach (path undisclosed) |
| Damage | Possible leak of member names, mobile numbers and dates of birth |
| Cause | Presumed abnormal external access to the training institute website server; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.30: The breach is presumed to have started around this time, but the initial intrusion time has not been confirmed. [Reported]
- 11.2: Traces of a breach were found while inspecting the training institute website's production server. [Reported]
- 11.5: The association posted a "Notice regarding suspected personal information leak incident at the association's training institute" on its website and said, "It has not yet been confirmed whether personal information was actually leaked externally or what the specific scope of damage is." [Official]
- 11.6: It was reported that analysis was under way with an external security firm and that security solutions were being installed and a monitoring system built. The article does not say whether KISA or the PIPC were notified. [Reported]

## 2. Attack Techniques

- Abnormal external access is presumed, but the attack path and whether personal information was accessed or exfiltrated have not been confirmed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Korea Association of Realtors training institute server hacked… scope of leak under investigation (2026.11.6)](https://www.dailysecu.com/news/articleView.html?idxno=209351))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu 11.6 article

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the training institute website for web shells and upload paths, admin page access control, and unpatched components.
- **Cause undisclosed:** Separate the training member DB from the web server and keep DB query logs so there is evidence to determine whether data was exfiltrated.

## References

- Dailysecu, [Exclusive] Korea Association of Realtors training institute server hacked… scope of leak under investigation (2026.11.6): https://www.dailysecu.com/news/articleView.html?idxno=209351

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
