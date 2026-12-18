# [Incident Record] MSI Loan (엠에스아이대부) (internal systems)

> Summary: Scale undisclosed; resident registration numbers, loan disbursement accounts, etc. leaked. Undisclosed (unauthorized access to internal systems via external attack; under investigation with authorities).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0327-MSI-LOAN |
| Target | MSI Loan (엠에스아이대부) (internal systems) |
| Category | Domestic |
| Occurred | 2.13 |
| Disclosed | 3.27 |
| Type | Unauthorized access to internal systems |
| Damage | Scale undisclosed; resident registration numbers, loan disbursement accounts, etc. leaked |
| Cause | Undisclosed (unauthorized access to internal systems via external attack; under investigation with authorities) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 2.13: From this day until March 23, there was unauthorized access to internal systems via an external attack. [Reported]
- 3.23: The company first noticed signs of the intrusion. [Reported]
- 3.27: It posted a leak notice and apology on its website; leaked items were listed as name, resident registration number, address, mobile phone, email, loan disbursement account, workplace information, business registration number, etc. [Reported]
- 3.27: The industry raised the possibility that the same perpetrator was behind the NR Capital Loan (앤알캐피탈대부) incident. [Inferred]

## 2. Attack Techniques

- The company said only that there was unauthorized access to internal systems via an external attack; the exact circumstances are under investigation with the authorities. [Reported] ([New Daily (뉴데일리), "Breached again" … after NR Capital, now MSI Loan: a 'personal data leak domino' (2026.3.27)](https://biz.newdaily.co.kr/site/data/html/2026/03/27/2026032700226.html))
- The industry raised the possibility that it was the same perpetrator as the NR Capital Loan incident. [Inferred] ([New Daily, "Breached again" … after NR Capital, now MSI Loan: a 'personal data leak domino' (2026.3.27)](https://biz.newdaily.co.kr/site/data/html/2026/03/27/2026032700226.html))
- The Financial Supervisory Service (FSS) explained that the lending-industry hacks worked by infecting employee PCs with malware while they visited external sites and then accessing DBs and business systems through them, but did not name the companies. [Reported] ([SBS Biz, FSS meets lending industry: "Severe sanctions if data leaks due to insufficient security measures" (2026.5.13)](https://biz.sbs.co.kr/amp/article/20000310025))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: New Daily report; reports on the FSS lending-industry meeting (SBS Biz, Money Today)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Given the FSS explanation that lending-industry hacks in the same period came through malware infection of employee PCs, first review access control between work PCs and the customer DB. (based on inferred path)
- **Cause undisclosed:** Since the intrusion lasted over a month, put in place detection of mass DB queries and external transfers, and encrypt resident registration numbers and account numbers.

## References

- New Daily, "Breached again" … after NR Capital, now MSI Loan: a 'personal data leak domino' (2026.3.27): https://biz.newdaily.co.kr/site/data/html/2026/03/27/2026032700226.html
- SBS Biz, FSS meets lending industry: "Severe sanctions if data leaks due to insufficient security measures" (2026.5.13): https://biz.sbs.co.kr/amp/article/20000310025
- Money Today (머니투데이), Lender hacking incidents keep erupting.. FSS summons lending-industry CEOs (2026.5.13): https://www.mt.co.kr/finance/2026/05/13/2026051312164554728

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
