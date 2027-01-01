# [Incident Record] JERA (power generation, Japan)

> Summary: Over 400 records exfiltrated, email addresses and business partner data. Unauthorized system access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1129-JERA |
| Target | JERA (power generation, Japan) |
| Category | Overseas |
| Occurred | Undisclosed (detected around 11.28) |
| Disclosed | 11.29 |
| Type | Data leak |
| Damage | Over 400 records exfiltrated, email addresses and business partner data |
| Cause | Unauthorized system access; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- JERA, Japan's largest power generation company, announced a data leak resulting from unauthorized system access on November 29 [Official].
- Over 400 records were exfiltrated and may have included email addresses and business partner information [Reported].

## 2. Attack Techniques

- The intrusion was detected the day before the notice, and a follow-up notice was issued on November 30. [Official] ([SecurityWeek, Hackers Exfiltrate Data From Japanese Power Giant JERA (2026.12)](https://www.securityweek.com/hackers-exfiltrate-data-from-japanese-power-giant-jera/))
- The company said power generation facilities and electricity supply were not affected. [Official] ([SecurityWeek, Hackers Exfiltrate Data From Japanese Power Giant JERA (2026.12)](https://www.securityweek.com/hackers-exfiltrate-data-from-japanese-power-giant-jera/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: SecurityWeek.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths to business systems handling business partner data.
- **IT/OT separation:** Re-verify the boundary so a business network compromise does not cross into the generation control network.

## References

- SecurityWeek, Hackers Exfiltrate Data From Japanese Power Giant JERA (2026.12.1): https://www.securityweek.com/hackers-exfiltrate-data-from-japanese-power-giant-jera/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
