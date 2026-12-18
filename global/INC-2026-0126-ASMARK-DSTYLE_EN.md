# [Incident Record] ASMARQ (아스마크) D style web (Japan)

> Summary: Fraudulent point redemption on a survey panel site; service temporarily suspended. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0126-ASMARK-DSTYLE |
| Target | ASMARQ D style web (Japan) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.26 |
| Type | Fraudulent use |
| Damage | Fraudulent point redemption; service temporarily suspended |
| Cause | Fraudulent point redemption via unauthorized access; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japanese research company ASMARQ announced on January 26 that there had been unauthorized access to its survey panel site 'D style web' and that points had been fraudulently redeemed, and it briefly suspended the service [Official].

## 2. Attack Techniques

- Fraudulent point redemption occurred on D style web. [Official] ([ScanNetSecurity, January 2026 information leak incidents: article list by cause: unauthorized access (2026.1)](https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))
- The company temporarily suspended the service. [Official] ([ScanNetSecurity, January 2026 information leak incidents: article list by cause: unauthorized access (2026.1)](https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))
- The scale of fraudulent redemption and whether accounts were taken over were not disclosed. [Reported] ([ScanNetSecurity, January 2026 information leak incidents: article list by cause: unauthorized access (2026.1)](https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))
- The intrusion method and vulnerability type are undisclosed. Where we looked: ScanNetSecurity January unauthorized access list.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Add login attempt limits and additional authentication before redemption to the point redemption function.
- **Anomalous redemption detection:** Automatically hold point redemptions concentrated from one account or IP in a short time.

## References

- ScanNetSecurity, January 2026 information leak incidents: article list by cause: unauthorized access (2026.1): https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
