# [Incident Record] Charter Communications (Spectrum, USA)

> Summary: Customer data leak confirmed; 40 million records claimed (4.9 million accounts per HIBP). SSO takeover via voice phishing claimed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0526-CHARTER |
| Target | Charter Communications (Spectrum, USA) |
| Category | Overseas |
| Occurred | 4.1 (attacker claim) |
| Disclosed | 5.26 |
| Type | Data leak |
| Damage | Customer data leaked; 4.9 million accounts per HIBP count |
| Cause | Claimed takeover of an employee SSO account via voice phishing |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US telecom Charter (Spectrum) confirmed the incident on May 26 after a ShinyHunters leak extortion threat [Official]. It said sensitive personal information and telecom subscription information (CPNI) were not exfiltrated [Official].

## 2. Attack Techniques

- Charter said it was aware of the situation and was notifying the relevant authorities in line with its security procedures. [Official] ([BleepingComputer, Charter confirms data breach after ShinyHunters extortion threat (2026.05.26)](https://www.bleepingcomputer.com/news/security/charter-confirms-data-breach-after-shinyhunters-extortion-threat/))
- ShinyHunters claimed that on April 1 it took over an employee's Microsoft Entra account via voice phishing and downloaded customer records from Salesforce. [Claimed] ([BleepingComputer, Charter confirms data breach after ShinyHunters extortion threat (2026.05.26)](https://www.bleepingcomputer.com/news/security/charter-confirms-data-breach-after-shinyhunters-extortion-threat/))
- The attacker claimed 40 million records, including names, emails, addresses, phone numbers, plans, support tickets and some CPNI. [Claimed] ([BleepingComputer, Charter confirms data breach after ShinyHunters extortion threat (2026.05.26)](https://www.bleepingcomputer.com/news/security/charter-confirms-data-breach-after-shinyhunters-extortion-threat/))
- HIBP later counted the published data as 4.9 million accounts. [Reported] ([Privacy Guides, Data Breach Roundup (May 29 - June 4, 2026) (2026.06.05)](https://www.privacyguides.org/news/2026/06/05/data-breach-roundup-may-29-june-4-2026/))

## 3. Prevention Checkpoints

- **Help desk and SSO:** Verify identity through a different channel for MFA reset and device registration requests received by phone (based on inferred path).
- **SaaS bulk exports:** Get alerts on bulk exports and API queries in CRMs such as Salesforce (based on inferred path).

## References

- BleepingComputer, Charter confirms data breach after ShinyHunters extortion threat (2026.05.26): https://www.bleepingcomputer.com/news/security/charter-confirms-data-breach-after-shinyhunters-extortion-threat/
- Privacy Guides, Data Breach Roundup (May 22 - 28, 2026) (2026.05.29): https://www.privacyguides.org/news/2026/05/29/data-breach-roundup-may-22-28-2026/
- Privacy Guides, Data Breach Roundup (May 29 - June 4, 2026) (2026.06.05): https://www.privacyguides.org/news/2026/06/05/data-breach-roundup-may-29-june-4-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
