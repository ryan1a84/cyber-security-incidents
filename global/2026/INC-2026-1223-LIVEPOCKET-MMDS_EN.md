# [Incident Record] LivePocket (KDDI unit e-tickets, via NHN Techorus MMDS mail service, Japan)

> Summary: 10,399,360 email addresses, about 280,000 with mail content. Flaw in mail vendor's management app gave attacker admin rights.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-LIVEPOCKET-MMDS |
| Target | LivePocket (KDDI unit e-tickets, via NHN Techorus MMDS mail service, Japan) |
| Category | Overseas |
| Occurred | 12.6-12.7 |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | 10,399,360 email addresses, about 280,000 with mail content |
| Cause | Flaw in mail vendor's management app gave attacker admin rights |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- LivePocket said on December 23 that it treats 10,399,360 email addresses as leaked through a breach of MMDS, a mail service run by NHN Techorus. It had announced the possibility earlier. The date of that first notice could not be confirmed. [Reported]
- For 280,895 of them, mail subjects, bodies or attachments are included. These may hold name, event, quantity and amount, plus payment and phone numbers for convenience store payments. Card data and login passwords are not included. [Reported]
- NHN Techorus shut MMDS down in stages from the night of December 7 and said all contract customers may be affected. [Reported]

## 2. Attack Techniques

- On December 6 the attacker accessed the MMDS management server and used a vulnerability in the management app to gain administrator rights. Some environments were also entered by another route. [Reported] ([Techno-Edge, NHN Techorus MMDS may have leaked recipient data and DKIM private keys (2026.12)](https://www.techno-edge.net/article/2026/12/10/5969.html))
- The DKIM private key used to sign mail may also have leaked, so LivePocket revoked it on December 10. [Reported] ([Techno-Edge, LivePocket leaks 10,399,360 email addresses via outsourced mail service (2026.12)](https://www.techno-edge.net/article/2026/12/24/6151.html))
- Where we looked: Keitai Watch, Techno-Edge.

## 3. Prevention Checkpoints

- **Rotate DKIM keys:** When a mail vendor is breached, remove its DKIM record from DNS at once and switch to a new key.
- **Mail log retention:** Have the vendor delete recipient addresses and message bodies within days of sending.
- **Data in mail:** Show payment and phone numbers on a logged-in page instead of writing them in emails.

## References

- Keitai Watch, LivePocket leaks about 10.39 million email addresses (2026.12.24): https://k-tai.watch.impress.co.jp/docs/news/2167805.html
- Techno-Edge, LivePocket leaks 10,399,360 email addresses via outsourced mail service (2026.12.24): https://www.techno-edge.net/article/2026/12/24/6151.html
- Techno-Edge, NHN Techorus MMDS may have leaked recipient data and DKIM private keys (2026.12.10): https://www.techno-edge.net/article/2026/12/10/5969.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
