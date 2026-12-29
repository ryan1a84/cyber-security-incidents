# [Incident Record] ITreview (IT product review site, ITcrowd, Japan)

> Summary: Up to 379,510 records: names, emails, phones, employers, departments. Flaw in an internal-only management system exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-ITREVIEW |
| Target | ITreview (IT product review site, ITcrowd, Japan) |
| Category | Overseas |
| Occurred | 12.11 |
| Disclosed | 12.25 |
| Type | Vulnerability exploitation |
| Damage | Up to 379,510 records: names, emails, phones, employers, departments |
| Cause | Flaw in an internal-only management system exploited |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.11, about 16:00, to 12.14, 16:11: Unauthorized access to the management system continued. [Official]
- Malicious programs were found on 12.12 and 12.14. The regulator and police were told on 12.15. [Official]
- The site remains down. The count includes duplicates. [Official]

## 2. Attack Techniques

- The system was internal-only with source restrictions, yet a flaw let the attacker in. The flaw is not named. [Official] ([ITcrowd, Notice on unauthorized access to ITreview (2026.12.25)](https://itcrowd.co.jp/news/2242/))
- Where we looked: ITcrowd notice.

## 3. Prevention Checkpoints

- **Internal tools:** Patch internal tools too, and put another authentication step in front of login.
- **Cut off on detection:** Cut outside access the day malware is found. It took two days here.

## References

- ITcrowd, Notice on unauthorized access to ITreview (2026.12.25): https://itcrowd.co.jp/news/2242/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
