# [Incident Record] Toomics (투믹스) (internal business services)

> Summary: Source code of internal business services such as a translation tool exposed; no impact on customer information (per company). Undisclosed (vulnerabilities fixed and credentials changed after KISA notified of signs of a hacking attempt).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1208-TOOMICS-SRC |
| Target | Toomics (internal business services) |
| Category | Domestic |
| Occurred | 3.23 |
| Disclosed | 12.8 |
| Type | Internal system breach / source code leak |
| Damage | Source code of internal business services such as a translation tool exposed; no impact on customer information (per company) |
| Cause | Undisclosed (vulnerabilities fixed and credentials changed after KISA notified of signs of a hacking attempt) |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 3.23: After receiving word from KISA of signs of a hacking attempt, the company confirmed that the source code of employee services such as an internal translation tool had been exposed externally. [Reported]
- 3.23: The company fixed security vulnerabilities and changed credentials, and said that because internal business systems and customer services are separated, there was no impact on members' personal information or usage history. [Reported]
- 12.8: This first became known together with reports of an outage caused by an external attack in December. [Reported]

## 2. Attack Techniques

- The company explained that it learned of the incident when KISA notified it of signs of a hacking attempt, and that what was exposed was the source code of employee services such as an internal translation tool. [Reported] ([Digital Daily (디지털데일리), [Exclusive] "Signs of hacking again within a year?"… Toomics outage due to external attack (2026.12.8)](https://www.ddaily.co.kr/page/view/2026120812174893008))
- The company said it fixed security vulnerabilities and changed credentials as measures, and did not disclose the intrusion path. [Reported] ([Digital Daily, [Exclusive] "Signs of hacking again within a year?"… Toomics outage due to external attack (2026.12.8)](https://www.ddaily.co.kr/page/view/2026120812174893008))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Digital Daily 12.8 report (confirmed); News Journalism (뉴스저널리즘) 3.24 article on hacker 888's claim (not found)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Given the explanation that credentials were changed, start by checking access key management for internal repositories and business tools and whether they were exposed externally.
- **Cause undisclosed:** Scan source code for hardcoded keys and connection details and revoke them, and monitor repository access logs so issues are caught before an outside agency notifies you.

## References

- Digital Daily, [Exclusive] "Signs of hacking again within a year?"… Toomics outage due to external attack (2026.12.8): https://www.ddaily.co.kr/page/view/2026120812174893008

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
