# [Incident Record] Wynn Resorts (US)

> Summary: Employee data stolen; 800,000 records including SSNs is a claim. Theft and extortion by ShinyHunters; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0224-WYNN-RESORTS |
| Target | Wynn Resorts (US) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.24 |
| Type | Data leak |
| Damage | Employee data stolen; 800,000 records including SSNs is a claim |
| Cause | Theft and extortion by ShinyHunters; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Casino resort operator Wynn Resorts confirmed that a third party took employee data [Official]. ShinyHunters posted it on its leak site and then removed it; a demand of about USD 1.5 million (22.34 BTC) was reported, and the company said only that it "was told the data was deleted" [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The company said "an unauthorized third party acquired certain employee data" and that operations and customer services were not affected. [Official] ([SecurityWeek, Wynn Resorts Confirms Data Breach After Hackers Remove It From Leak Site (2026.2)](https://www.securityweek.com/wynn-resorts-confirms-data-breach-after-hackers-remove-it-from-leak-site/))
- On February 20, ShinyHunters listed Wynn on its leak site, claiming to hold over 800,000 records including SSNs, and set a deadline of February 24. [Claimed] ([SecurityWeek, Wynn Resorts Confirms Data Breach After Hackers Remove It From Leak Site (2026.2)](https://www.securityweek.com/wynn-resorts-confirms-data-breach-after-hackers-remove-it-from-leak-site/))
- The Register reported a demand of 22.34 BTC (about USD 1.5 million). The company did not answer whether it paid and said "the attackers said they deleted the data". [Reported] ([SecurityWeek, Wynn Resorts Confirms Data Breach After Hackers Remove It From Leak Site (2026.2)](https://www.securityweek.com/wynn-resorts-confirms-data-breach-after-hackers-remove-it-from-leak-site/))
- SecurityWeek said this group often uses voice phishing and SSO account takeover, but did not link this to the case. [Inferred] ([SecurityWeek, Wynn Resorts Confirms Data Breach After Hackers Remove It From Leak Site (2026.2)](https://www.securityweek.com/wynn-resorts-confirms-data-breach-after-hackers-remove-it-from-leak-site/))
- Where we looked: SecurityWeek, CM-Alliance February roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review the helpdesk reset procedures and MFA enrollment changes for SaaS/SSO accounts holding HR data.
- **HR data:** Reduce the number of people allowed to view identifiers such as employee SSNs and monitor bulk exports.

## References

- SecurityWeek, Wynn Resorts Confirms Data Breach After Hackers Remove It From Leak Site (2026.2): https://www.securityweek.com/wynn-resorts-confirms-data-breach-after-hackers-remove-it-from-leak-site/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
