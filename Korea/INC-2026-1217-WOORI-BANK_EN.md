# [Incident Record] Woori Bank (우리은행) (partner service application system)

> Summary: 14,175 records (13,437 employees, 738 applicants) of names, IDs and contacts. Hack of the partner service application system, AI-assisted attack; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-WOORI-BANK |
| Target | Woori Bank (우리은행) (partner service application system) |
| Category | Domestic |
| Occurred | 12.15 |
| Disclosed | 12.17 |
| Type | Business system hacking |
| Damage | 14,175 records (13,437 employees, 738 applicants) of names, IDs and contacts |
| Cause | Hack of the partner service application system, AI-assisted attack; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.17: The bank said its internal partner service application system was hacked and 14,175 personal data records leaked: 738 records of applicants and 13,437 records of bank employees. [Reported]
- 12.17: Leaked items were name, user ID, phone number and email address. It explained that resident registration numbers and financial information did not leak. [Reported]
- 12.17: It sent notification emails to victims and said it would compensate any damage. The dates of occurrence and detection were not disclosed. [Reported]
- Incident timeline document (reported 12.30): Attack attempts were detected around 13:00 on 12.14. Data left within 17 minutes from 00:53 on 12.15. [Reported]
- The Financial Security Institute asked for a check at 02:56 on 12.15, but the service was stopped at 18:28 on 12.16, about 40 hours later. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The only explanation is that AI technology was used in the attack and the attacking IPs were reportedly located in South America and Europe. [Reported] ([Boannews (보안뉴스), Woori Bank leaks 14,000 personal data records... partner service application system hacked (2026.12.17)](https://www.boannews.com/news/articleView.html?idxno=148067))
- Where we looked: Boannews report, Dailysecu December listing.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Inventory externally reachable auxiliary systems, such as partner/application systems that also hold employee information, and review lookup permissions and call-rate limits.
- **Abnormal calls from overseas IPs:** Set detection rules for repeated lookups concentrated from overseas IPs.

## References

- Boannews, Woori Bank leaks 14,000 personal data records... partner service application system hacked (2026.12.17): https://www.boannews.com/news/articleView.html?idxno=148067
- Seoul Shinmun, Woori Bank hacked despite 12-hour warning (2026.12.30): https://www.seoul.co.kr/news/economy/finance/2026/12/30/20261230031004

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
