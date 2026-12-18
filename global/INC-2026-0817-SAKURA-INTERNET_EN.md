# [Incident Record] Sakura Internet (cloud/hosting, Japan)

> Summary: Up to 1.36 million sales management system member accounts possibly exposed. Use of intrusion credentials and malware installation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0817-SAKURA-INTERNET |
| Target | Sakura Internet (cloud/hosting, Japan) |
| Category | Overseas |
| Occurred | Before 8.9 |
| Disclosed | 8.17 |
| Type | Data leak |
| Damage | Up to 1.36 million sales management system member accounts possibly exposed |
| Cause | Use of intrusion credentials and malware installation |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japanese cloud provider Sakura Internet announced illegal access to some customer environments on its rental servers (583 accounts) on 8.17, and illegal access to its sales management system (up to 1,360,563 accounts) on 8.19 [Official]. It said no data exfiltration from the sales management system was confirmed.

## 2. Attack Techniques

- On August 9 the company detected illegal access to some customer environments on its rental servers, and malware was installed on some servers. [Official] ([Unitis, 2026年8月 セキュリティインシデントニュースまとめ (August 2026 security incident news roundup) (2026)](https://unitis.jp/articles/24442/))
- The breach of the sales management system (member and contract data) occurred before the rental server detection, affecting member IDs, names, addresses, phone numbers, emails, dates of birth and contract information. [Official] ([Bitdefender, Sakura Internet hack may affect 1.36 million accounts (2026.08)](https://www.bitdefender.com/en-us/blog/hotforsecurity/sakura-internet-breach-1-36-million-accounts))
- The company said it revoked the credentials used in the intrusion and removed the malware, suggesting stolen credentials were used. [Official] ([Bitdefender, Sakura Internet hack may affect 1.36 million accounts (2026.08)](https://www.bitdefender.com/en-us/blog/hotforsecurity/sakura-internet-breach-1-36-million-accounts))
- It said it could not confirm whether the two incidents are directly linked. [Reported] ([Bitdefender, Sakura Internet hack may affect 1.36 million accounts (2026.08)](https://www.bitdefender.com/en-us/blog/hotforsecurity/sakura-internet-breach-1-36-million-accounts))

## 3. Prevention Checkpoints

- **Internal system accounts:** Apply MFA and access location restrictions to sales/member management system accounts, and rotate service account keys periodically. (based on inferred path)
- **Separation:** Cut access paths between the hosting operations network and the member DB, and check logs for whether a breach on one side spreads to the other.
- **Reduce damage:** Detect bulk queries and exports of the member DB.

## References

- Bitdefender, Sakura Internet hack may affect 1.36 million accounts (2026.08.20): https://www.bitdefender.com/en-us/blog/hotforsecurity/sakura-internet-breach-1-36-million-accounts
- Unitis, 2026年8月 セキュリティインシデントニュースまとめ (August 2026 security incident news roundup) (2026): https://unitis.jp/articles/24442/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
