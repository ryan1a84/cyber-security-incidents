# [Incident Record] VisualArts (비주얼아츠) (Key "anemoi", Japan)

> Summary: Pre-release game master data leaked, up to about 13,500 personal data records. Cloud storage account taken over.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0604-VISUAL-ARTS |
| Target | VisualArts (Key "anemoi", Japan) |
| Category | Overseas Game Company |
| Occurred | 4.19 |
| Disclosed | 6.4 |
| Type | Data leak |
| Damage | Pre-release game master data leaked, up to about 13,500 personal data records |
| Cause | Takeover of cloud storage account used by internal portal |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Master data for "anemoi", an unreleased new title from VisualArts, known for the Key brand, was posted on an overseas website [Official].
- A cloud storage account used by the internal portal was compromised, and up to about 13,500 personal data records of customers, business partners and employees may have been leaked [Official].
- New orders at the official store VA STORE were halted. Development outputs and personal data were stored in the same storage [Inferred].

## 2. Attack Techniques

- The breach was discovered on April 19 when master data for the unreleased game "anemoi" was published without authorization on an overseas website. [Official] ([GameBusiness.jp, VisualArts unauthorized access, possible leak of up to about 13,500 personal data records including customers and My Number (2026.6)](https://www.gamebusiness.jp/article/2026/06/04/27114.html))
- A third party appears to have stolen credentials for the cloud storage used by the internal portal system and taken internal data stored there. [Official] ([ScanNetSecurity, VisualArts unauthorized access, pre-release game master data uploaded to overseas website (2026.6)](https://scan.netsecurity.ne.jp/article/2026/06/12/55483.html))
- It filed a preliminary report with the Personal Information Protection Commission on May 11 and disclosed on June 4. [Official] ([GameBusiness.jp, VisualArts unauthorized access, possible leak of up to about 13,500 personal data records including customers and My Number (2026.6)](https://www.gamebusiness.jp/article/2026/06/04/27114.html))
- Data possibly leaked: about 8,600 individual customers, about 1,859 individual business partners (about 484 including My Number), about 1,452 corporate business partners, about 1,007 applicants, and about 114 current and former employees (including My Number and some ID images). [Official] ([GameBusiness.jp, VisualArts unauthorized access, possible leak of up to about 13,500 personal data records including customers and My Number (2026.6)](https://www.gamebusiness.jp/article/2026/06/04/27114.html))
- It halted new VA STORE orders until security was confirmed, reviewed access rights and authentication, and introduced 24-hour monitoring by an outside firm. [Official] ([GameBusiness.jp, VisualArts unauthorized access, possible leak of up to about 13,500 personal data records including customers and My Number (2026.6)](https://www.gamebusiness.jp/article/2026/06/04/27114.html))
- How the cloud storage credentials were stolen has not been disclosed.

## 3. Prevention Checkpoints

- **Cloud storage accounts:** Apply MFA and IP restrictions to storage accounts/keys used by the internal portal and rotate them regularly.
- **Leak detection:** Alert on bulk downloads of master/build data, and monitor overseas leak sites.
- **Data separation:** Keep My Number and ID images in storage with separate permissions from development materials.

## References

- GameBusiness.jp, VisualArts unauthorized access, possible leak of up to about 13,500 personal data records including customers and My Number (2026.6.4): https://www.gamebusiness.jp/article/2026/06/04/27114.html
- ScanNetSecurity, VisualArts unauthorized access, pre-release game master data uploaded to overseas website (2026.6.12): https://scan.netsecurity.ne.jp/article/2026/06/12/55483.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
