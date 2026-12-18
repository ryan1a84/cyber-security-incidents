# [Incident Record] Keimyung University (계명대학교) (academic mobile server)

> Summary: Student/employee IDs, dates of birth, some encrypted resident registration numbers, etc. External hack of academic mobile server, intrusion method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-KEIMYUNG-UNIV |
| Target | Keimyung University (academic mobile server) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.2 |
| Type | Server hack |
| Damage | Student/employee IDs, dates of birth, some encrypted resident registration numbers, etc. |
| Cause | External hack of academic mobile server, intrusion method undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.27: The university confirmed signs of a personal data leak from a hack of the academic mobile server. [Reported]
- 12.2: Reported that student and employee IDs and dates of birth, and for some people encrypted resident registration numbers, names, and gender were leaked. The scale was not given in this report. [Reported]

## 2. Attack Techniques

- Beyond the leak resulting from the academic mobile server being hacked, the attack method and attacker were not disclosed. [Reported] ([Maeil Shinmun (매일신문), About 70,000 accounts at 18 universities including Inje, Pusan, Chungnam hacked (Roundup) (2026.12.2)](https://www.imaeil.com/page/view/2026120214424239566))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Maeil Shinmun; web search (university notice and Newsis report not found)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review API authentication/authorization checks and unpatched components on the externally exposed academic mobile server, and remove items not needed by the mobile service, such as resident registration numbers, from that server's DB.
- **Cause undisclosed:** It is better to set volume-based alerts so that bulk per-student-ID lookups on the mobile server are noticed immediately.

## References

- Maeil Shinmun, About 70,000 accounts at 18 universities including Inje, Pusan, Chungnam hacked… 24-fold gap between Pusan National University notice and Ministry of Education tally (Roundup) (2026.12.2): https://www.imaeil.com/page/view/2026120214424239566

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
