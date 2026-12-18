# [Incident Record] Korea Local Information Research & Development Institute (한국지역정보개발원, KLID) (Webmail)

> Summary: Emails and names of 6,020 people, 653 files (about 7GB). A vulnerable program not removed at build time; access with ID and password without OTP.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0916-KLID-WEBMAIL |
| Target | Korea Local Information Research & Development Institute (Webmail) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 9.16 |
| Type | Web service intrusion |
| Damage | Emails and names of 6,020 people, 653 files (about 7GB) |
| Cause | A vulnerable program not removed at build time; access with ID and password without OTP |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- A vulnerable program not removed at build time; access with ID and password without OTP
- 9.7 Signs of unauthorized access and viewing confirmed after notification by security authorities [Reported]
- 9.16 Website notice; attacker IPs blocked and vulnerable program removed [Official]
- 10.6 At the parliamentary audit, the president admitted the leftover vulnerable program was the path [Reported]

## 2. Attack Techniques

- The vulnerable program should have been removed when the email system was built in 2018. [Reported] ([Financial News (파이낸셜뉴스), Public Administration and Security Committee audit: KLID webmail hacking (2026.10.6)](https://www.fnnews.com/news/202610061843598933))
- It was pointed out that the leftover program was exploited in an attack 8 years after the build. [Reported] ([Financial News, Public Administration and Security Committee audit: KLID webmail hacking (2026.10.6)](https://www.fnnews.com/news/202610061843598933))
- Audit coverage put the stolen data at about 6GB. [Reported] ([Financial News, Public Administration and Security Committee audit: KLID webmail hacking (2026.10.6)](https://www.fnnews.com/news/202610061843598933))

## 3. Prevention Checkpoints

- **Leftover build programs:** Find and delete programs left on the webmail server from the build. (based on inferred path)
- **Webmail login:** Make OTP mandatory for external webmail access. (based on inferred path)
- **Webmail access logs:** Detect in-house bulk viewing of mail and attachments from unfamiliar IPs.

## References

- Special Economy (스페셜경제), Korea Local Information Research & Development Institute webmail breached… personal data leaked (2026.9.17): https://www.speconomy.com/news/articleView.html?idxno=418023
- Financial News, Public Administration and Security Committee audit: KLID webmail hacking (2026.10.6): https://www.fnnews.com/news/202610061843598933

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
