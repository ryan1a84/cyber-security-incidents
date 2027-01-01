# [Incident Record] Tohoku Electrical Safety Inspection Association (home inspections, Japan)

> Summary: Up to 6 million household and ~50,000 business records possibly leaked. Signs of third-party access to a server folder, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-TOHOKU-ELECTRICAL-SAFETY |
| Target | Tohoku Electrical Safety Inspection Association (home inspections, Japan) |
| Category | Overseas |
| Occurred | 12.20 detected |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | Up to 6 million household and ~50,000 business records possibly leaked |
| Cause | Signs of third-party access to a server folder, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The association, which inspects electrical equipment in six Tohoku prefectures and Niigata, detected suspicious outside communications on some servers at about 4 am on December 20 and isolated them. [Reported]
- It covers up to 6 million customer numbers, names and addresses for leakage surveys and about 50,000 business contract records, some with bank account numbers. An actual leak has not been confirmed. [Reported]

## 2. Attack Techniques

- Evidence shows a third party accessed a folder on the server. [Reported] ([TechnoEdge, Tohoku safety association, up to 6 million customer records may have leaked (2026.12)](https://www.techno-edge.net/article/2026/12/24/6131.html))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([TechnoEdge, Tohoku safety association, up to 6 million customer records may have leaked (2026.12)](https://www.techno-edge.net/article/2026/12/24/6131.html))
- Where we looked: TechnoEdge, Business+IT.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, reduce internet-facing servers and remote access accounts first.
- **Entrusted data:** Delete inspection lists received from the power company when each survey round ends.

## References

- TechnoEdge, Tohoku safety association, up to 6 million customer records may have leaked (2026.12.24): https://www.techno-edge.net/article/2026/12/24/6131.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
