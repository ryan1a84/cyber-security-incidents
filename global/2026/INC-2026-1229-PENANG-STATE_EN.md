# [Incident Record] Penang State Government (test server, Malaysia)

> Summary: Test server breach confirmed; over 100,000 ID records is the attacker's claim. Unauthorized access to a test server; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-PENANG-STATE |
| Target | Penang State Government (test server, Malaysia) |
| Category | Overseas |
| Occurred | alert 12.28 |
| Disclosed | 12.29 |
| Type | Data leak |
| Damage | Test server breach confirmed; over 100,000 ID records is the attacker's claim |
| Cause | Unauthorized access to a test server; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.28: A monitoring firm flagged a claim that 100,014 applicant records had leaked. [Claimed]
- 12.29: The state confirmed the test server breach and shut it. It said live systems were not involved. [Reported]
- All users were required to reset passwords. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([The Star, Penang confirms data breach (2026.12.29)](https://www.thestar.com.my/news/nation/2026/12/29/penang-confirms-data-breach-shuts-down-affected-server))
- Where we looked: The Star.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Find and close internet-facing test servers.
- **Test data:** Use generated values instead of real ID numbers in testing.

## References

- The Star, Penang confirms data breach (2026.12.29): https://www.thestar.com.my/news/nation/2026/12/29/penang-confirms-data-breach-shuts-down-affected-server

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
