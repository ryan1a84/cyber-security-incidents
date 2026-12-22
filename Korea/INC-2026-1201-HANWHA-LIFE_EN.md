# [Incident Record] Hanwha Life (한화생명) (direct sales website)

> Summary: Names, dates of birth, addresses, etc. of 169 customers and 119 insurance agents. Unauthorized access to the direct sales website; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1201-HANWHA-LIFE |
| Target | Hanwha Life (한화생명) (direct sales website) |
| Category | Domestic |
| Occurred | 11.30 |
| Disclosed | 12.1 |
| Type | External hacking (path undisclosed) |
| Damage | Names, dates of birth, addresses, etc. of 169 customers and 119 insurance agents |
| Cause | Unauthorized access to the direct sales website; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.30: In the morning, it identified access attempts by an unauthorized outsider on the direct sales website, and confirmed a personal data leak in the afternoon. [Reported]
- 11.30: It blocked the related IPs and suspended the direct sales website from 7 p.m. [Reported]
- 12.1: It disclosed the leak of names, dates of birth, gender, addresses, etc. of 288 people, including 169 customers and 119 insurance agents, and reported to KISA and the financial authorities. [Reported]

## 2. Attack Techniques

- It said an unauthorized outsider accessed the direct sales website and that the exact circumstances are under investigation. [Reported] ([MTN, Hanwha Life leaks personal data of 288 customers and agents in external hack (2026.12.1)](https://news.mtn.co.kr/article/2026120117390674784))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: MTN report; SBS Biz and Herald listings

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check whether any customer or agent lookup function on the direct sign-up website lacks object-level authorization checks. (based on inferred path)
- **Cause undisclosed:** Set up detection rules that block repeated lookups and abnormal requests from a single IP in real time.

## References

- MTN, Hanwha Life leaks personal data of 288 customers and agents in external hack (2026.12.1): https://news.mtn.co.kr/article/2026120117390674784

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
