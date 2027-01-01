# [Incident Record] Osaic Wealth (brokerage and wealth management, US)

> Summary: 3.33 million people; names, SSNs, account numbers. Unauthorized access, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-OSAIC-WEALTH |
| Target | Osaic Wealth (brokerage and wealth management, US) |
| Category | Overseas |
| Occurred | 11.1–11.9 |
| Disclosed | 12.2 |
| Type | Data leak |
| Damage | 3.33 million people; names, SSNs, account numbers |
| Cause | Unauthorized access, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US independent broker-dealer and investment adviser Osaic (formerly Advisor Group) reported a personal data leak affecting about 3.33 million people to state governments [Official].
- No group has yet claimed responsibility [Reported].

## 2. Attack Techniques

- The attacker accessed the systems from November 1 to 9, and evidence of unauthorized access was found on November 9. [Official] ([SecurityWeek, Osaic Wealth Data Breach Affects 3.3 Million Individuals (2026.12)](https://www.securityweek.com/osaic-wealth-data-breach-affects-3-3-million-individuals/))
- Per the Oregon filing, 3,336,120 people are affected, and the system stored customer information such as names, SSNs, account numbers, email addresses and phone numbers. [Official] ([SecurityWeek, Osaic Wealth Data Breach Affects 3.3 Million Individuals (2026.12)](https://www.securityweek.com/osaic-wealth-data-breach-affects-3-3-million-individuals/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: SecurityWeek (citing California and Oregon filings), Privacy Guides weekly roundup. [Reported] ([SecurityWeek, Osaic Wealth Data Breach Affects 3.3 Million Individuals (2026.12)](https://www.securityweek.com/osaic-wealth-data-breach-affects-3-3-million-individuals/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking external paths and administrator accounts that reach systems storing customer accounts and SSNs.
- **High-risk items:** Encrypt SSNs and account numbers separately and detect bulk lookups.

## References

- SecurityWeek, Osaic Wealth Data Breach Affects 3.3 Million Individuals (2026.12.2): https://www.securityweek.com/osaic-wealth-data-breach-affects-3-3-million-individuals/
- Privacy Guides, Data Breach Roundup (Nov 27 - Dec 3, 2026) (2026.12.4): https://www.privacyguides.org/news/2026/12/04/data-breach-roundup-nov-27-dec-3-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
