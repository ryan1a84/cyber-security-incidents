# [Incident Record] Japan MLIT (serviced senior housing information system, Japan)

> Summary: Names, emails and phones of 62,202 business and 276 local government contacts. Unauthorized access to a system run by an association, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-MLIT-SATSUKI-JUTAKU |
| Target | Japan MLIT (serviced senior housing information system, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.25 |
| Type | Data leak |
| Damage | Names, emails and phones of 62,202 business and 276 local government contacts |
| Cause | Unauthorized access to a system run by an association, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Unauthorized access and a leak were confirmed at the registry system run by the Association for Elderly Housing. [Official]
- It includes names, titles and office addresses of 36,821 executives. The system holds no resident data. Figures are preliminary. [Official]
- All functions were stopped and applications are taken by other means. It is separate from the mail system incident announced the same day (INC-2026-1225-MLIT-MAIL-SYSTEM). [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The operator is investigating. [Official] ([MLIT, release on the serviced senior housing system leak (2026.12.25)](https://www.mlit.go.jp/report/press/house07_hh_000322.html))
- Where we looked: MLIT release, @SOHO explainer.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Ministries should obtain access logs directly from operators of outsourced registries.
- **Impersonation emails:** Warn registered businesses about emails posing as the ministry or the association.

## References

- MLIT, release on the serviced senior housing system leak (2026.12.25): https://www.mlit.go.jp/report/press/house07_hh_000322.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
