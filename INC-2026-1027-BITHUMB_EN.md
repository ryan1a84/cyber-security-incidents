# [Incident Record] Bithumb (빗썸)

> Summary: 7,159+ people, ID card copies of 844 people. Intrusion into mobile groupware.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1027-BITHUMB |
| Target | Bithumb |
| Category | Domestic |
| Occurred | 10.12 |
| Disclosed | 10.27 |
| Type | Business system |
| Damage | 7,159+ people, ID card copies of 844 people |
| Cause | Intrusion into mobile groupware |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Internal mobile groupware, separate from the trading system, was breached, and even ID card copies, bank accounts and transaction histories were leaked [Official/Reported].
- October 12, 13:49: Intrusion began [Reported]
- October 27, 12:14: Detected (about 15 days later). Access continued for about 3 hours even after detection [Reported].
- It was initially announced as an incident of about 1 hour on October 27, then corrected in a follow-up investigation.

## 2. Attack Techniques

- The breached system is the internal mobile groupware 'DaouOffice'. [Reported] ([MTN, Bithumb internal system hacked… additional personal data leak confirmed (2026.11.26)](https://news.mtn.co.kr/article/2026112617095541469))
- Bithumb said it had finished remediating the vulnerability that caused the incident (type undisclosed). [Official] ([Blockmedia (블록미디어), Additional Bithumb hacking damage confirmed… personal data leaked for over two weeks (2026.11.25)](https://www.blockmedia.co.kr/archives/1170542))
- A security review of all externally exposed services is under way. [Official] ([Blockmedia, Additional Bithumb hacking damage confirmed… personal data leaked for over two weeks (2026.11.25)](https://www.blockmedia.co.kr/archives/1170542))
- Data on 5,600 customers was DRM-protected and could not be viewed externally. [Official] ([Blockmedia, Additional Bithumb hacking damage confirmed… personal data leaked for over two weeks (2026.11.25)](https://www.blockmedia.co.kr/archives/1170542))
- The follow-up investigation increased the leaked data items from 16 to 19. [Reported] ([Blockmedia, Additional Bithumb hacking damage confirmed… personal data leaked for over two weeks (2026.11.25)](https://www.blockmedia.co.kr/archives/1170542))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking patches and access authentication on the externally exposed mobile groupware (DaouOffice).
- **Groupware attachments:** Delete customer ID card copies uploaded to groupware once the work is complete.

## References

- Digital Today (디지털투데이), Bithumb undetected for 15 days (2026.11.25): https://www.digitaltoday.co.kr/en/view/130813/bithumb-hack-damage-larger-failed-to-detect-breach-for-over-two-weeks
- MTN, Bithumb internal system hacked… additional personal data leak confirmed (2026.11.26): https://news.mtn.co.kr/article/2026112617095541469
- Blockmedia, Additional Bithumb hacking damage confirmed… personal data leaked for over two weeks (2026.11.25): https://www.blockmedia.co.kr/archives/1170542

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
