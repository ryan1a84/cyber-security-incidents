# [Incident Record] AMED (medical R&D agency, online review system ARS, Japan)

> Summary: ~156,000 files leaked, including research proposals. Review system accessed, malicious program planted, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-AMED-ARS |
| Target | AMED (medical R&D agency, online review system ARS, Japan) |
| Category | Overseas |
| Occurred | 12.18 |
| Disclosed | 12.25 |
| Type | Data leak |
| Damage | ~156,000 files leaked, including research proposals |
| Cause | Review system accessed, malicious program planted, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 18 the research review system ARS was accessed, and about 156,000 files left it, including research proposals, interim and final evaluation reports and attachments. [Reported]
- Names, affiliations, birth dates, genders and emails of review committee members, with their scores and comments, very likely leaked too. [Reported]
- AMED stopped the system on December 19 and disclosed it on the 25th. No breach was found on A-POST and AMS, which run on separate infrastructure. [Reported]

## 2. Attack Techniques

- A malicious program was detected and quarantined at 0:23 on December 19, the attack source was blocked at 7:42 and all external access at 13:38. [Reported] ([Business+IT, AMED review system breached, about 156,000 files leaked (2026.12)](https://www.sbbit.jp/article/cont1/189708))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([Business+IT, AMED review system breached, about 156,000 files leaked (2026.12)](https://www.sbbit.jp/article/cont1/189708))
- Where we looked: Business+IT, AMED notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once findings are out, check externally exposed systems built like ARS first.
- **Time to isolate:** Set a rule to cut external access at once when malware is found, not half a day later.
- **Archive review data:** Move proposals and reviewer data for finished projects off the online system.

## References

- Business+IT, AMED review system breached, about 156,000 files leaked (2026.12.26): https://www.sbbit.jp/article/cont1/189708

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
