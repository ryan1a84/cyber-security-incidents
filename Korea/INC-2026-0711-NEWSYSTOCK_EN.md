# [Incident Record] Newsystock (뉴지스탁)

> Summary: About 42,700 people; IDs, nicknames, member ID numbers, etc. An employee opened a phishing email, the admin account was compromised and went undetected for four months.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0711-NEWSYSTOCK |
| Target | Newsystock |
| Category | Domestic |
| Occurred | 3.3 |
| Disclosed | 7.11 |
| Type | Phishing (admin account takeover) |
| Damage | About 42,700 people; IDs, nicknames, member ID numbers, etc. |
| Cause | An employee opened a phishing email, the admin account was compromised and went undetected for four months |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- An employee opened a phishing email, the admin account was compromised and went undetected for four months
- 3.3 unauthorized access to the admin account via phishing email [Official]
- 7.8 detected after notification by investigators; own detection failed [Official]
- Reported to KISA, PIPC and the Financial Supervisory Service (FSS); admin privileges and PCs checked [Official]
- 12.24: All members were warned again after unauthorized access on 12.20–12.21. See the separate record INC-2026-1224-NEWSYSTOCK-2. [Reported]

## 2. Attack Techniques

- The investigation found admin privileges were obtained through phishing, not a system vulnerability. [Reported] ([Dailysecu (데일리시큐), Newsystock admin account compromised via phishing email (2026.7.16)](https://www.dailysecu.com/news/articleView.html?idxno=207630))
- The admin account was used to access member information and Coinzenport usage information. [Reported] ([Dailysecu, Newsystock admin account compromised via phishing email (2026.7.16)](https://www.dailysecu.com/news/articleView.html?idxno=207630))
- The company reported the domain used in the attack and blocked the phishing emails. [Official] ([Dailysecu, Newsystock admin account compromised via phishing email (2026.7.16)](https://www.dailysecu.com/news/articleView.html?idxno=207630))
- Experts speculate it was an APT-style technique, exfiltrating small amounts over a long period to avoid detection. [Inferred] ([ZDNet Korea (지디넷코리아), Newsystock leaks data of 40,000 people, 'in the dark for four months' (2026.7.16)](https://zdnet.co.kr/view/?no=20260716104346))

## 3. Prevention Checkpoints

- **Admin accounts:** Apply MFA and source IP restrictions to admin logins.
- **Admin queries:** Continuously review the volume and timing of member information queries by admin accounts.

## References

- Kuki News (쿠키뉴스), Investment platform breached by a single phishing email… 'Newsystock' personal data leak (2026.7.11): https://kukinews.com/article/view/kuk202607110013
- ZDNet Korea, Newsystock leaks data of 40,000 people, 'in the dark for four months' (2026.7.16): https://zdnet.co.kr/view/?no=20260716104346
- Dailysecu, Newsystock admin account compromised via phishing email… member personal data leaked (2026.7.16): https://www.dailysecu.com/news/articleView.html?idxno=207630

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8 and 4.5
