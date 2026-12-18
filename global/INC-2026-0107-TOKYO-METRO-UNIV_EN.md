# [Incident Record] Tokyo Metropolitan University (Japan)

> Summary: Unauthorized access to a faculty member's Google account, phishing emails disguised as document sharing sent.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0107-TOKYO-METRO-UNIV |
| Target | Tokyo Metropolitan University (Japan) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.7 |
| Type | Account takeover |
| Damage | Faculty member's Google account taken over, phishing emails sent |
| Cause | Unauthorized use of a faculty member's Google account |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Tokyo Metropolitan University corporation announced on January 7 that there had been unauthorized access to the Google account of a faculty member in the Graduate School of Management [Official]. It noticed only after phishing emails disguised as document sharing were sent from that account [Official].

## 2. Attack Techniques

- A third party accessed the Google account of a faculty member in the Graduate School of Management without authorization. [Official] ([ScanNetSecurity, January 2026 data leak incidents, articles by cause: unauthorized access (2026.1)](https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))
- The hijacked account was used to send phishing emails disguised as document sharing notifications, and the university learned of the compromise from these emails. [Official] ([ScanNetSecurity, January 2026 data leak incidents, articles by cause: unauthorized access (2026.1)](https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))
- How the account credentials were stolen has not been disclosed. [Reported] ([ScanNetSecurity, January 2026 data leak incidents, articles by cause: unauthorized access (2026.1)](https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))

## 3. Prevention Checkpoints

- **Faculty and staff accounts:** Require phishing-resistant two-factor authentication (security keys, passkeys) on Google accounts.
- **Sending anomaly detection:** Automatically block an account that sends a large number of sharing notifications or emails externally in a short time. (based on inferred path)

## References

- ScanNetSecurity, January 2026 data leak incidents, articles by cause: unauthorized access (2026.1): https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
