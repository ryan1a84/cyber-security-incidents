# [Incident Record] Air Premia (에어프레미아) (Mixpanel)

> Summary: Under investigation; names, dates of birth, contact details. Exfiltrated via a compromise of the analytics SaaS Mixpanel.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1212-AIR-PREMIA-MIXPANEL |
| Target | Air Premia (Mixpanel) |
| Category | Domestic |
| Occurred | 11.26 |
| Disclosed | 12.12 |
| Type | Supply chain (SaaS) |
| Damage | Under investigation; names, dates of birth, contact details |
| Cause | Exfiltrated via a compromise of the analytics SaaS Mixpanel |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-21 |

## 1. Incident Overview

- The web/app usage analytics SaaS Mixpanel was compromised on November 26 (UTC); Air Premia was notified of exfiltration on December 9 and posted a notice [Official].
- No compromise of Air Premia's own systems was confirmed.
- Sending names, dates of birth and phone numbers to an analytics tool widened the damage [Inferred].
- This is the second third-party vendor incident within about two weeks, following the November case at outsourced call-center processor MetaM (메타엠).

### Downstream/chain impact

- 12.12: Content platform Laiky (라이키) (operator TPC (티피씨)) also announced that, due to the Mixpanel compromise, 60 users' member ID numbers, nicknames, gender, country, adult status, sign-up method, ad referral source and estimated access region were exfiltrated. Exfiltration was on 12.1 and the Mixpanel report was received on 12.10. Names, emails, phone numbers, passwords and payment data were not included. [Reported]
- 12.10: Online learning platform Taling (탈잉) also announced a member data leak from the Mixpanel breach. Unauthorized access ran 11.27–11.30, and on 12.11 it revised the notice from 85 to 101 people. Items are name, email, mobile, date of birth, gender, company, member number, access region, OS and last login; passwords, payment data and addresses were not included. It reported to the Personal Information Protection Commission. [Reported]

## 2. Attack Techniques

- A vulnerable media upload endpoint in the Mixpanel web app was the entry point. [Reported] ([Cybernews, Mixpanel investigates security breach (2026.12.7)](https://cybernews.com/security/mixpanel-security-incident-media-upload-vulnerability/))
- The vulnerability was in third-party open-source software used by the web app; the company did not disclose the CVE. [Official] ([BleepingComputer, Mixpanel discloses new security breach (2026.12.5)](https://bleepingcomputer.com/news/security/mixpanel-discloses-new-security-breach-impacting-customers))
- Suspicious activity was found on November 30 (UTC) and malicious IPs were blocked; the root cause was fixed on December 1. [Official] ([Air Premia notice, Notice of personal data leak (2026.12.10)](https://www.airpremia.com/a/ko/customer/notice/828))
- Mixpanel logged out all users, rotated internal credentials and revoked OAuth permissions of connected apps. [Official] ([BleepingComputer, Mixpanel discloses new security breach (2026.12.5)](https://bleepingcomputer.com/news/security/mixpanel-discloses-new-security-breach-impacting-customers))
- It disabled project-secret authentication for the export and query APIs and allowed only service accounts. [Official] ([BleepingComputer, Mixpanel discloses new security breach (2026.12.5)](https://bleepingcomputer.com/news/security/mixpanel-discloses-new-security-breach-impacting-customers))
- Affected items included, besides member data, usage environment and behavioral data such as browser and access region. [Official] ([Air Premia notice, Notice of personal data leak (2026.12.10)](https://www.airpremia.com/a/ko/customer/notice/828))

## 3. Prevention Checkpoints

- **SaaS integration permissions:** Rotate Mixpanel project secrets and use service accounts only.
- **Vendor notification deadline:** Put a breach notification deadline into the contract with the analytics SaaS.
- **Sending to analytics tools:** Do not send names, dates of birth or contact details to analytics SaaS.

## References

- Dailysecu (데일리시큐), Air Premia Mixpanel incident (2026.12.12): https://www.dailysecu.com/news/articleView.html?idxno=210194
- Cybernews, Mixpanel investigates security breach (2026.12.7): https://cybernews.com/security/mixpanel-security-incident-media-upload-vulnerability/
- BleepingComputer, Mixpanel discloses new security breach (2026.12.5): https://bleepingcomputer.com/news/security/mixpanel-discloses-new-security-breach-impacting-customers
- Air Premia notice, Notice of personal data leak (2026.12.10): https://www.airpremia.com/a/ko/customer/notice/828
- Dailysecu, Content platform Laiky leaks user personal data in aftermath of Mixpanel hack (2026.12.18): https://www.dailysecu.com/news/articleView.html?idxno=210335
- Dailysecu (데일리시큐), Taling leaks personal data of 101 members after external service hack (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210375

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
