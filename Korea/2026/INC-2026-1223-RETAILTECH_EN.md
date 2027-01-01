# [Incident Record] Retailtech (리테일테크) (maintenance request and B2BMall management systems)

> Summary: Database encrypted; names, mobile numbers, emails and addresses at risk; scale undisclosed. Ransomware on a server database; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-RETAILTECH |
| Target | Retailtech (리테일테크) (maintenance request and B2BMall management systems) |
| Category | Domestic |
| Occurred | 12.22 |
| Disclosed | 12.23 |
| Type | Ransomware |
| Damage | Database encrypted; names, mobile numbers, emails and addresses at risk; scale undisclosed |
| Cause | Ransomware on a server database; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.22: The company estimates the server database was encrypted that day. [Reported]
- 12.23, about 06:00: The infection was found, reported to KISA and the server isolated. [Reported]
- The data sat on two systems already out of service. No leak is confirmed. [Reported]

## 2. Attack Techniques

- The ransomware strain, entry path and flaw are undisclosed. [Reported] ([Naeoe Gyeongje TV, Retailtech hit by ransomware (2026.12.29)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029836))
- Where we looked: Naeoe Gyeongje TV (citing the company notice).

## 3. Prevention Checkpoints

- **Cause undisclosed:** First look for retired servers still on the network.
- **Retired systems:** Delete personal data when a service is shut down.

## References

- Naeoe Gyeongje TV, Retailtech hit by ransomware (2026.12.29): https://www.nbntv.co.kr/news/articleView.html?idxno=4029836

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
