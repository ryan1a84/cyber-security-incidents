# [Incident Record] Yodobashi Camera (electronics retail, Japan)

> Summary: 10,432,119 customer email addresses. Unauthorized access to a system linking external services, method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-YODOBASHI-CAMERA |
| Target | Yodobashi Camera (electronics retail, Japan) |
| Category | Overseas |
| Occurred | 11.18-12.6 |
| Disclosed | 12.14 |
| Type | Data leak |
| Damage | 10,432,119 customer email addresses |
| Cause | Unauthorized access to a system linking external services, method undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- A third party accessed a system linking external services from November 18 to December 6. The company noticed on December 10, shut the system down and announced it on December 14. [Reported]
- 10,432,119 customer email addresses leaked. The company said names, addresses, passwords and card data were not involved. [Reported]
- It paused marketing email and is adopting BIMI, which shows a verified sender logo. Many phishing emails imitating its notices were later confirmed. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([TechnoEdge, 10.43 million Yodobashi customer email addresses leaked (2026.12)](https://www.techno-edge.net/article/2026/12/14/6002.html))
- Where we looked: TechnoEdge, ScanNetSecurity (headline).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review keys and allow lists of systems that exchange data with external services.
- **Catch long intrusions:** Alert within a day when an integration system sends out more customer data than usual.
- **Prepare for phishing:** After an address leak, set DMARC to reject and publish examples of fake emails.

## References

- TechnoEdge, 10.43 million Yodobashi customer email addresses leaked (2026.12.14): https://www.techno-edge.net/article/2026/12/14/6002.html
- ScanNetSecurity, many phishing emails imitating Yodobashi notices confirmed (2026.12.25): https://scan.netsecurity.ne.jp/article/2026/12/25/57163.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
