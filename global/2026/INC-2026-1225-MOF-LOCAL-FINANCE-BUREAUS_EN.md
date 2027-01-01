# [Incident Record] Ministry of Finance (network of Local Finance Bureaus, Japan)

> Summary: Network used by all 10 finance bureaus accessed, no leak confirmed. Unauthorized access to shared bureau network, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-MOF-LOCAL-FINANCE-BUREAUS |
| Target | Ministry of Finance (network of Local Finance Bureaus, Japan) |
| Category | Overseas |
| Occurred | 2026.11 detected |
| Disclosed | 12.25 |
| Type | Unauthorized access |
| Damage | Network used by all 10 finance bureaus accessed, no leak confirmed |
| Cause | Unauthorized access to shared bureau network, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The Ministry of Finance announced on December 25 that it had detected unauthorized access in late November to a network used by all 10 Local Finance Bureaus. [Reported]
- It said no specific damage such as a data leak had been confirmed and that operations were not affected. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([NHK, unauthorized access to network used by Local Finance Bureaus nationwide, no damage, says ministry (2026.12)](https://news.web.nhk/newsweb/na/nd-20261225de97827))
- Where we looked: NHK (only the opening of the article is public).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, review access logs on links between bureaus, going back before November.
- **Limit spread:** Segment the network by region and open only needed traffic so one breached bureau does not expose the others.

## References

- NHK, unauthorized access to network used by Local Finance Bureaus nationwide, no damage, says ministry (2026.12.25): https://news.web.nhk/newsweb/na/nd-20261225de97827

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
