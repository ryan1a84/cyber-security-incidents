# [Incident Record] Provincial/metropolitan education offices and schools (learning Google Workspace)

> Summary: 112,890 learning Google accounts taken over. Abnormal logins and mass unauthorized password changes; 2FA optional for staff.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1007-EDU-GOOGLE-ACCT |
| Target | Provincial/metropolitan education offices and schools (learning Google Workspace) |
| Category | Domestic |
| Occurred | 9.26 |
| Disclosed | 10.7 |
| Type | Account takeover |
| Damage | 112,890 learning Google accounts taken over |
| Cause | Abnormal logins and mass unauthorized password changes; 2FA optional for staff |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.26: Anomalous activity began at dawn on Google accounts of schools under the Daejeon Office of Education (대전교육청); the office only found out on the 28th after a call from a school. [Reported]
- 10.4: Google notified of mass unauthorized password changes, and the Daejeon Office of Education blocked logins for all accounts. [Reported]
- 10.7: First reported that passwords of 75,000-plus accounts at about 200 Daejeon schools and educational institutions had been changed without authorization. [Reported]
- 10.22: The Ministry of Education tallied 112,890 affected accounts (Daejeon 74,246, Seoul 35,500, Gyeongnam 1,757, Jeonnam/Gwangju 941, Gyeonggi 446) and sent an official notice to all provincial/metropolitan education offices to change passwords. The figure of 477 institutions in the lead list could not be confirmed in the original. [Reported]

## 2. Attack Techniques

- The attacker logged in abnormally to learning Google accounts and then changed passwords en masse without authorization. [Reported] ([Yonhap News (연합뉴스), 'Daejeon Office of Education has most Google account takeovers… also learned of attack late' (2026.11.11)](https://supple.kr/news/cmwbo6xub1idqal9ptm4zo9ba))
- The Daejeon Office of Education mandated two-factor authentication only for institutional administrator accounts, with staff accounts optional, and did not know the two-factor authentication coverage at the time of the incident. [Reported] ([Yonhap News, 'Daejeon Office of Education has most Google account takeovers… also learned of attack late' (2026.11.11)](https://supple.kr/news/cmwbo6xub1idqal9ptm4zo9ba))
- The account takeover method (credential stuffing, phishing, etc.) was not disclosed. [Reported] ([Money Today (머니투데이), Learning Google accounts of 6 education offices: '110,000 hacked'… 3.6 million passwords changed (2026.10.22)](https://supple.kr/news/cmvj8a9dz00b011x9n746sn0b))

## 3. Prevention Checkpoints

- **Learning accounts:** Eliminate initial/shared passwords of accounts bulk-issued during the COVID period and enforce two-factor authentication up to staff accounts.
- **Workspace admin console:** Configure bulk password change and overseas login alerts to go straight to the education office's security staff, catching them before Google notifies.
- **Account cleanup:** Suspend or delete unused graduate and dormant accounts to reduce the number of accounts exposed to takeover.

## References

- YTN, Daejeon Office of Education: '70,000-plus Google account passwords' changed without authorization (2026.10.7): https://www.ytn.co.kr/_ln/0115_202610070947535342
- Money Today, Learning Google accounts of 6 education offices: '110,000 hacked'… 3.6 million passwords changed (2026.10.22): https://supple.kr/news/cmvj8a9dz00b011x9n746sn0b
- Yonhap News, 'Daejeon Office of Education has most Google account takeovers… also learned of attack late' (2026.11.11): https://supple.kr/news/cmwbo6xub1idqal9ptm4zo9ba

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
