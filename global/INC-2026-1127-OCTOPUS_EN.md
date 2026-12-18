# [Incident Record] Octopus (transit card and payments, Hong Kong)

> Summary: About 600,000 FPS payee records and about 700 ID document copies. Unauthorized access to the FPS transfer connection segment; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-OCTOPUS |
| Target | Octopus (transit card and payments, Hong Kong) |
| Category | Overseas |
| Occurred | 11.27 |
| Disclosed | 11.27 |
| Type | Data leak |
| Damage | About 600,000 FPS payee records and about 700 ID document copies |
| Cause | Unauthorized access to the FPS transfer connection segment; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- When first announcing the system attack on November 27 (Fri), the company said information on about 7,500 customers and about 22,000 merchants was involved [Reported].
- In a second announcement on December 2, it expanded the scope to about 600,000 FPS (Hong Kong's Faster Payment System) payee records (name, bank name, mobile number) and about 700 copies of ID documents collected for personalized card applications [Official].
- It said there were no account numbers, cards, login details or passwords, and no fund movements or financial losses were confirmed [Official].

## 2. Attack Techniques

- The breach occurred in the connection segment linking Octopus and FPS, and transfers to banks by mobile number were temporarily affected. [Reported] ([China Daily HK, Follow-up report on Octopus FPS payee record leak (2026.12.3)](https://www.chinadailyhk.com/article/643672))
- The intrusion method and vulnerability type are undisclosed. The company only referred to "an unauthorized third party." [Official] ([The Standard, Octopus cyberattack exposes 600,000 FPS payee records, 700 ID copies (2026.12.2)](https://www.thestandard.com.hk/finance/article/350283/Octopus-cyberattack-exposes-600000-FPS-payee-records-700-ID-copies))
- It commissioned two external security firms to investigate and reported to the Office of the Privacy Commissioner for Personal Data (PCPD) and others. [Official] ([The Standard, Octopus cyberattack exposes 600,000 FPS payee records, 700 ID copies (2026.12.2)](https://www.thestandard.com.hk/finance/article/350283/Octopus-cyberattack-exposes-600000-FPS-payee-records-700-ID-copies))
- Where we looked: The Standard, China Daily HK reports.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking API authentication and payee lookup permissions in the transfer integration segment.
- **ID document copies:** Check the retention period and separate storage of ID document copies collected for personalized card applications.

## References

- The Standard, Octopus cyberattack exposes 600,000 FPS payee records, 700 ID copies (2026.12.2): https://www.thestandard.com.hk/finance/article/350283/Octopus-cyberattack-exposes-600000-FPS-payee-records-700-ID-copies
- China Daily HK, Follow-up report on Octopus FPS payee record leak (2026.12.3): https://www.chinadailyhk.com/article/643672

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
