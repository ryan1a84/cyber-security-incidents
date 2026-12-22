# [Incident Record] RSUPPORT (알서포트) (RemoteCall SaaS Operations Site)

> Summary: Customer company names, operations admins' contact details and agents' emails; scale undisclosed. Unauthorized access to the SaaS operations site; intrusion path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1101-RSUPPORT-REMOTECALL |
| Target | RSUPPORT (RemoteCall SaaS Operations Site) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.1 |
| Type | Unauthorized access |
| Damage | Customer company names, operations admins' contact details and agents' emails; scale undisclosed |
| Cause | Unauthorized access to the SaaS operations site; intrusion path under investigation |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.28: RSUPPORT confirmed a security breach of the RemoteCall SaaS operations site; the first signs were found on an internal developer's PC. [Official]
- 10.29: The company blocked the unauthorized access path and reported the breach to KISA. [Official]
- 11.1: A leak of some customer company names, operations admins' contact details and agents' emails was confirmed, and it was reported that there were no signs of leaks of end customers' personal data or remote support data. [Reported]

## 2. Attack Techniques

- An external attacker gained unauthorized access to the RemoteCall SaaS operations site. [Official] ([Dailysecu (데일리시큐), [Exclusive] RSUPPORT 'RemoteCall' hacked… personal data of customer admins and agents leaked (2026.11.1)](https://www.dailysecu.com/news/articleView.html?idxno=209217))
- The first signs were found on an internal developer's PC, but whether this PC was the intrusion path and whether developer accounts or credentials were stolen were not confirmed. [Reported] ([Dailysecu, [Exclusive] RSUPPORT 'RemoteCall' hacked… personal data of customer admins and agents leaked (2026.11.1)](https://www.dailysecu.com/news/articleView.html?idxno=209217))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; searches of Boannews (보안뉴스), Electronic Times (전자신문) and ZDNet Korea (지디넷)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review access permissions and stored credentials leading from developer PCs to the operations site, and apply multi-factor authentication and source IP restrictions to the operations site's admin functions. (based on inferred path)
- **Customer staff:** Combine warnings about targeted phishing aimed at the leaked admin contact details and agent emails with stronger mail filtering.

## References

- Dailysecu, [Exclusive] RSUPPORT 'RemoteCall' hacked… personal data of customer admins and agents leaked (2026.11.1): https://www.dailysecu.com/news/articleView.html?idxno=209217

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
