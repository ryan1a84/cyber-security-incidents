# [Incident Record] Taekwang Network Information (태광네트웍정보) (business Microsoft 365 OneDrive)

> Summary: Part of OneDrive data, staff names and contact details. Abnormal access to a business OneDrive account; how the account was compromised undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1017-TAEKWANG-NETINFO |
| Target | Taekwang Network Information (business Microsoft 365 OneDrive) |
| Category | Domestic |
| Occurred | 10.12 |
| Disclosed | 10.17 |
| Type | Unauthorized access to cloud business account |
| Damage | Part of OneDrive data, staff names and contact details |
| Cause | Abnormal access to a business OneDrive account; how the account was compromised undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.12: There was abnormal external access to a business Microsoft 365 OneDrive account (per company notice). [Reported]
- 10.17: Dailysecu (데일리시큐) exclusively reported a claim by the ransomware/extortion group Everest that it had stolen company data; this was passed to the company via KISA. [Reported]
- 10.21: The company posted a "Notice of personal data leak" on its website, acknowledging the leak of part of that account's data and staff names and mobile phone numbers or emails, and said it had reported to the PIPC and KISA. [Official]
- 10.23: Everest claims about 263.71GB and 54,581 files (device configurations, credentials, part of source code, etc.), but the actual scope has not been verified. [Claimed]

## 2. Attack Techniques

- The company said the point of entry was abnormal access to a Microsoft 365 OneDrive account used for work. How the account was compromised has not been disclosed. [Reported] ([Dailysecu, [Exclusive follow-up] Network/security firm Taekwang Network Information officially admits hacking and data leak… hacking group claims 263GB stolen, concerns over spreading supply-chain security impact on public sector and companies (2026.10.23)](https://www.dailysecu.com/news/articleView.html?idxno=209013))
- Encryption of servers or work PCs (ransomware infection) was not confirmed. [Reported] ([Dailysecu, [Exclusive follow-up] Network/security firm Taekwang Network Information officially admits hacking and data leak… hacking group claims 263GB stolen, concerns over spreading supply-chain security impact on public sector and companies (2026.10.23)](https://www.dailysecu.com/news/articleView.html?idxno=209013))
- Everest (a Russian-speaking group active since late 2020 in data theft, extortion and selling initial access) claimed to have stolen 263.71GB and 54,581 files. [Claimed] ([Dailysecu, [Exclusive follow-up] Network/security firm Taekwang Network Information officially admits hacking and data leak… hacking group claims 263GB stolen, concerns over spreading supply-chain security impact on public sector and companies (2026.10.23)](https://www.dailysecu.com/news/articleView.html?idxno=209013))
- The company learned of the incident not through its own detection but through a KISA notification after media reports. [Reported] ([Dailysecu, [Exclusive follow-up] Network/security firm Taekwang Network Information officially admits hacking and data leak… hacking group claims 263GB stolen, concerns over spreading supply-chain security impact on public sector and companies (2026.10.23)](https://www.dailysecu.com/news/articleView.html?idxno=209013))

## 3. Prevention Checkpoints

- **Microsoft 365 accounts:** Enforce MFA and conditional access (allowed countries, managed devices) on all business cloud accounts, and revoke all sessions and app tokens of accounts suspected of compromise.
- **OneDrive audit logs:** Alert on bulk downloads in a short time and logins from unfamiliar locations/devices, to catch it before an external notification.
- **Customer technical data:** Do not keep customers' device configurations and access information in personal storage, and advise customers within the leak scope to rotate device accounts and VPN credentials.

## References

- Dailysecu, [Exclusive follow-up] Network/security firm Taekwang Network Information officially admits hacking and data leak… hacking group claims 263GB stolen, concerns over spreading supply-chain security impact on public sector and companies (2026.10.23): https://www.dailysecu.com/news/articleView.html?idxno=209013

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
