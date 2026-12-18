# [Incident Record] KCC (business partner ordering system Smart Partner (스마트파트너))

> Summary: Names, contact numbers, emails and vehicle numbers of about 62,000 employees and delivery drivers. Illegal access to the partner online ordering system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1205-KCC-SMARTPARTNER |
| Target | KCC (business partner ordering system Smart Partner) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.5 |
| Type | Illegal access to ordering system |
| Damage | Names, contact numbers, emails and vehicle numbers of about 62,000 employees and delivery drivers |
| Cause | Illegal access to the partner online ordering system, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.5: KCC said that illegal access to its partner online ordering system 'Smart Partner' leaked the names, contact numbers, emails and vehicle numbers of about 62,000 employees and delivery drivers. [Reported]
- 12.5: It explained that it blocked the IPs, temporarily suspended the service, reported to the relevant authorities, notified the individuals, and is conducting a company-wide review with an outside specialist firm. [Reported]

## 2. Attack Techniques

- The only explanation given is that there was illegal access to the partner ordering system; the access method has not been disclosed. The company blocked the IP concerned. [Reported] ([Gukje News (국제뉴스) (republished on DCInside Gukje News gallery), KCC online ordering system hacked… personal data of about 62,000 people leaked (posted 2026.12.9)](https://gall.dcinside.com/gukjenews/52965))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Gukje News (DC republication); could not find the YTN original

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check the account authentication method and query API authorization checks of the externally exposed ordering system used by business partners and delivery drivers.

## References

- Gukje News (republished on DCInside Gukje News gallery), KCC online ordering system hacked… personal data of about 62,000 people leaked (posted 2026.12.9): https://gall.dcinside.com/gukjenews/52965

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
