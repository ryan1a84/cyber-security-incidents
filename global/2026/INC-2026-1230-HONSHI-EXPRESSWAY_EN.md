# [Incident Record] Honshu-Shikoku Bridge Expressway (emergency information sharing system, Japan)

> Summary: 192 records: surnames, titles and emails of 141 employees and 51 partner agency staff. Unauthorized access to the emergency sharing system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1230-HONSHI-EXPRESSWAY |
| Target | Honshu-Shikoku Bridge Expressway (emergency information sharing system, Japan) |
| Category | Overseas |
| Occurred | 12.28 |
| Disclosed | 12.30 |
| Type | Data leak |
| Damage | 192 records: surnames, titles and emails of 141 employees and 51 partner agency staff |
| Cause | Unauthorized access to the emergency sharing system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.28: Unauthorized access was detected and outside access cut. [Reported]
- 12.30: It was announced. Another 238 agency names and emails also leaked. [Reported]
- No leak of road users' data is confirmed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([KSB, Honshi Expressway leak after unauthorized access (Japanese) (2026.12.30)](https://news.ksb.co.jp/article/17173137))
- Where we looked: KSB, MediaDogs. The company notice was not read.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review accounts and logs of emergency-only cloud systems in normal times too.
- **Emergency contacts:** Reconfirm closure messages by a set phone number in case of impersonation.

## References

- KSB, Honshi Expressway leak after unauthorized access (Japanese) (2026.12.30): https://news.ksb.co.jp/article/17173137
- MediaDogs, Honshi Expressway breach, 192 records leaked (Japanese) (2026.12.30): https://mediadogs.jp/2026/12/30/honshi-expressway-data-leak/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
