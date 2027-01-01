# [Incident Record] POSCO E&C (포스코이앤씨) (The Sharp website)

> Summary: Member ID, name, date of birth, mobile number, encrypted password; scale undisclosed. Possible external hacking under investigation; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-POSCO-ENC-THESHARP |
| Target | POSCO E&C (The Sharp website) |
| Category | Domestic |
| Occurred | 12.17 |
| Disclosed | 12.18 |
| Type | Unauthorized access (path undisclosed) |
| Damage | Member ID, name, date of birth, mobile number, encrypted password; scale undisclosed |
| Cause | Possible external hacking under investigation; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-19 |

## 1. Incident Overview

- 12.17: The company noticed signs of a personal data leak from The Sharp website. [Reported]
- 12.18: It took the website offline and posted a leak notice. The 5 items are member ID, name, date of birth, mobile number and encrypted password; the number of records was not disclosed. [Official/Reported]
- 12.18: It reported to the PIPC and KISA. POSCO DX, which runs the website, reportedly sent monitoring staff, and an external security firm is investigating. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The company said it is investigating the path and scope with external hacking in mind. [Reported] ([Newsian (뉴시안), POSCO E&C hacked too… construction industry customer data security on 'alert' (2026.12.19)](https://www.newsian.co.kr/news/articleView.html?idxno=103516))
- It follows the GS E&C community facility reservation system case ([INC-2026-1030-GS-ENC-XI](INC-2026-1030-GS-ENC-XI_EN.md)) among construction companies' member sites. [Reported]
- Where we looked: Boannews 12.18 exclusive, Newsian 12.19 report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** List externally exposed sites whose operation is outsourced to a group IT company, such as sales and resident websites, and re-check them for vulnerabilities.
- **Damage reduction:** Delete old inactive member data, and store passwords with salted slow hashes.

## References

- Boannews (보안뉴스), [Exclusive] POSCO E&C personal data leak... 'The Sharp' website down (2026.12.18): https://www.boannews.com/news/articleView.html?idxno=148090
- Newsian (뉴시안), POSCO E&C hacked too… construction industry customer data security on 'alert' (2026.12.19): https://www.newsian.co.kr/news/articleView.html?idxno=103516

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
