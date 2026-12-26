# [Incident Record] Government of Nova Scotia and Nova Scotia Health (Canada)

> Summary: 17,007 internal files from 18 departments taken; care unaffected. Staff member tricked into clicking link by fake IT support.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-NOVA-SCOTIA-GOVERNMENT |
| Target | Government of Nova Scotia and Nova Scotia Health (Canada) |
| Category | Overseas |
| Occurred | 11.30 |
| Disclosed | 12.17 |
| Type | Data leak |
| Damage | 17,007 internal files from 18 departments taken; care unaffected |
| Cause | Staff member tricked into clicking link by fake IT support |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- At a December 17 news conference, the Nova Scotia government said internal operational systems were breached on November 30 and 17,007 files from 18 departments, including Health, Justice and Energy, were taken. [Reported]
- The government said the files are mostly how-to guides and blank forms, with no personal or payroll data. No clinical systems were compromised and health services were not disrupted. [Reported]
- People claiming to be a ransomware group said they have records on about one million patients and contacted the government, which is not engaging. [Claimed]

## 2. Attack Techniques

- The attacker posed as IT support staff and tricked a government employee into clicking a link, which gave access to an internal system. [Reported] ([Global News, Nova Scotia says alleged ransomware group behind cyberattack has made contact (2026.12)](https://globalnews.ca/news/12196743/nova-scotia-health-cyberattack/))
- Where we looked: Global News.

## 3. Prevention Checkpoints

- **Stop fake IT support:** Set a rule that IT never initiates contact to request a link click or remote access, and have staff verify by calling the official internal number.
- **Limit cross-department access:** Divide shared folder permissions so one employee account cannot download files from many departments.

## References

- Global News, Nova Scotia says alleged ransomware group behind cyberattack has made contact (2026.12.17): https://globalnews.ca/news/12196743/nova-scotia-health-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
