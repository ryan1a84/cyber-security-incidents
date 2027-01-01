# [Incident Record] Monogatari Corporation (모노가타리코퍼레이션) (Yakiniku King app, Japan)

> Summary: 10.78 million records leaked, almost all Yakiniku King app members. Unauthorized access to the member management system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1005-YAKINIKU-KING |
| Target | Monogatari Corporation (Yakiniku King app, Japan) |
| Category | Overseas |
| Occurred | 10.2 |
| Disclosed | 10.5 |
| Type | Data leak |
| Damage | Names, emails and phone numbers of 10.78 million app member records leaked |
| Cause | Unauthorized access to the official app's member management system; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Monogatari Corporation, which operates Yakiniku King, confirmed unauthorized access on October 2 and a leak of member information on October 3 [Official].
- Of 10.8 million app members, member IDs, names, emails and phone numbers of 10,788,963 records were leaked [Official].
- Passwords, dates of birth and usage history were not included, and the company said it does not store payment information [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The company only said the official app's member management system suffered unauthorized access, and that the cause and circumstances were under investigation. [Official] ([ASCII.jp, Yakiniku King Suffers Unauthorized Access, Data of 10.78 Million Leaked (2026.10.5)](https://ascii.jp/en/elem/000/004/440/4440100/))
- It took defensive measures such as blocking communications and continued to operate the app with strengthened security. [Official] ([ASCII.jp, Yakiniku King Suffers Unauthorized Access, Data of 10.78 Million Leaked (2026.10.5)](https://ascii.jp/en/elem/000/004/440/4440100/))
- Where we looked: ASCII.jp report summarizing the company announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the externally exposed APIs and admin access paths of the app's member management system.
- **Bulk lookups:** Set query volume limits and alerts that block bulk reads of member data from a single source.

## References

- ASCII.jp, Yakiniku King Suffers Unauthorized Access, Data of 10.78 Million Leaked (2026.10.5): https://ascii.jp/en/elem/000/004/440/4440100/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
