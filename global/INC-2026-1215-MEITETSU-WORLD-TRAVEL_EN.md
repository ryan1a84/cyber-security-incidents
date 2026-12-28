# [Incident Record] Meitetsu World Travel (travel agency, Japan)

> Summary: Up to about 4 million records under review, possibly incl. passport numbers. Unauthorized access to the customer web booking system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-MEITETSU-WORLD-TRAVEL |
| Target | Meitetsu World Travel (travel agency, Japan) |
| Category | Overseas |
| Occurred | 12.10 |
| Disclosed | 12.15 |
| Type | Data leak |
| Damage | Up to about 4 million records under review, possibly incl. passport numbers |
| Cause | Unauthorized access to the customer web booking system, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- Traces of outside access on December 10 were found in the customer web system used to book tours, transport and lodging. [Reported]
- The company is examining up to about 4 million records entered at booking, including names, addresses, contacts, birth dates, gender and passport numbers. The number leaked is not confirmed. [Reported]
- Booking and change services were stopped and the network was cut off, with no date for resumption. [Reported]
- Knock-on damage: The Gifu Prefectural Board of Education announced on 12.18 and 12.23 that data of students sent abroad may have leaked. The announced figures add up to 153 people and include passport numbers. [Reported]
- Data of three corporations that applied for a Mie Prefecture welfare worker subsidy also leaked. The company screened the applications; it reported on 12.24 and Mie disclosed it on 12.26. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Security NEXT, 顧客向けウェブから個人情報流出の可能性 - 名鉄観光サービス (2026.12)](https://www.security-next.com/194269))
- Where we looked: Security NEXT, ScanNetSecurity (headline).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Travel agencies running booking systems should review external access logs back to early December.
- **Minimize passport data:** Delete passport numbers after travel is completed and encrypt them separately while held.

## References

- Security NEXT, 顧客向けウェブから個人情報流出の可能性 - 名鉄観光サービス (2026.12.25): https://www.security-next.com/194269
- ScanNetSecurity, Meitetsu World Travel breach, up to about 4 million records possibly leaked (2026.12.17): https://scan.netsecurity.ne.jp/article/2026/12/17/57081.html
- @SOHO, 岐阜県教育委員会の情報漏洩の可能性 (2026.12.26): https://atsoho.com/blog/gifu-board-of-education-overseas-program-data-breach
- Mie Prefecture, unauthorized access at the subsidy screening contractor (2026.12.26): https://www.pref.mie.lg.jp/TOPICS/m0324000284.htm

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
