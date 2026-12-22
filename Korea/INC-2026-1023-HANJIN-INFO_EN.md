# [Incident Record] Hanjin Information Systems & Telecommunication (한진정보통신) (ITSM Site)

> Summary: Names and emails of 980 ITSM users. Abnormal access to the ITSM site; path undisclosed (internal account takeover claimed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1023-HANJIN-INFO |
| Target | Hanjin Information Systems & Telecommunication (ITSM Site) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.23 |
| Type | Unauthorized access (path undisclosed) |
| Damage | Names and emails of 980 ITSM users |
| Cause | Abnormal access to the ITSM site; path undisclosed (internal account takeover claimed) |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.21: Ransomware group n0n posted the attack on the dark web and claimed to have obtained 999 sets of account information, among other things. [Claimed]
- 10.22: Unauthorized external access to the ITSM site was first detected at 5:52 a.m. [Official]
- 10.23: A leak notice was posted on the website, announcing the leak of names and emails of 980 users. The company said passwords were not leaked. [Official]
- 10.24: It was reported that the company blocked the access path, reset passwords of all internal and external accounts, isolated the server, and reported to KISA and the PIPC. [Reported]

## 2. Attack Techniques

- An external attacker accessed the ITSM site by abnormal means and viewed some user data. The initial intrusion time and method were not disclosed. [Reported] ([Dailysecu (데일리시큐), Hanjin Group IT service company Hanjin Information Systems & Telecommunication hacked… concerns over aviation and logistics supply chain security threats (2026.10.24)](https://www.dailysecu.com/news/articleView.html?idxno=209036))
- n0n claimed to have taken over an internal account, but the company did not confirm this. [Claimed] ([Boannews (보안뉴스), Hanjin Information Systems & Telecommunication: personal data of 980 people leaked via unauthorized access to ITSM system (2026.10.24)](https://www.boannews.com/news/articleView.html?idxno=146722))
- The company said it would remediate security vulnerabilities in the ITSM system. [Reported] ([Boannews, Hanjin Information Systems & Telecommunication: personal data of 980 people leaked via unauthorized access to ITSM system (2026.10.24)](https://www.boannews.com/news/articleView.html?idxno=146722))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Boannews; Dailysecu

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review ITSM account authentication (multi-factor authentication, cleanup of shared and vendor/partner accounts) and view permissions.
- **Cause undisclosed:** Since emails of customer and vendor/partner users were leaked, monitor phishing impersonating Hanjin Information Systems & Telecommunication together with customers.

## References

- Dailysecu, Hanjin Group IT service company Hanjin Information Systems & Telecommunication hacked… concerns over aviation and logistics supply chain security threats (2026.10.24): https://www.dailysecu.com/news/articleView.html?idxno=209036
- Boannews, Hanjin Information Systems & Telecommunication: personal data of 980 people leaked via unauthorized access to ITSM system (2026.10.24): https://www.boannews.com/news/articleView.html?idxno=146722

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
