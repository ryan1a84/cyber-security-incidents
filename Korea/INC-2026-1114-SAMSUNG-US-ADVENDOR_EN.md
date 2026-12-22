# [Incident Record] Samsung Electronics (North American ad vendor)

> Summary: US TV viewing records, etc. (claimed). Incident at an ad data processing vendor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1114-SAMSUNG-US-ADVENDOR |
| Target | Samsung Electronics (North American ad vendor) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.14 |
| Type | Supply chain (outsourced processor) |
| Damage | US TV viewing records, etc. (claimed) |
| Cause | Incident at an ad data processing vendor |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Attacker claim. Vendor incident acknowledged by company] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Ransomware group N0n listed Samsung Electronics on its leak site on November 14 [Attacker claim].
- Company explanation: it became aware of an incident at a third-party vendor that helped process North American ad data, and is investigating with the vendor [Official].
- Claimed data: US smart TV viewing records (ACR), household-level location, ad model training data. Authenticity and whether personal data is included are unconfirmed.

## 2. Attack Techniques

- Samsung said the vendor's initial investigation found that some Samsung information may have been affected. [Official] ([Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19)](https://cybernews.com/security/samsung-smart-tv-data-breach/))
- The vendor handled ad data processing for the North American services business (Samsung Ads). [Official] ([Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19)](https://cybernews.com/security/samsung-smart-tv-data-breach/))
- When the negotiation timer ran out, n0n published about 220MB on its leak site. [Claimed] ([Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19)](https://cybernews.com/security/samsung-smart-tv-data-breach/))
- The published material reportedly included a Samsung data warehouse access questionnaire. [Claimed] ([Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19)](https://cybernews.com/security/samsung-smart-tv-data-breach/))
- In the same week, n0n also listed Visa, Mastercard, JPMorgan and others as victims. [Reported] ([Daily Security Review, Extortion Group n0n Leaks 220MB It Claims Is Samsung Data (2026.11.20)](https://dailysecurityreview.com/cyber-security/extortion-group-n0n-leaks-220mb-it-claims-is-samsung-data/))
- The vendor's name and the intrusion method were not disclosed. [Reported] ([Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19)](https://cybernews.com/security/samsung-smart-tv-data-breach/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review the scope of viewing records (ACR) passed to the ad vendor and the vendor's access rights.

## References

- SamMobile, Thousands of internal Samsung documents leaked (2026.12.11): https://www.sammobile.com/news/thousands-of-internal-samsung-documents-leaked-in-latest-cyberattack/
- Android Headlines, Samsung cloud partner breach (2026.12.11): https://www.androidheadlines.com/2026/12/samsung-cloud-partner-breach-internal-documents.html
- Cybernews, Samsung confirms data breach after hackers leak smart TVs data (2026.11.19): https://cybernews.com/security/samsung-smart-tv-data-breach/
- Daily Security Review, Extortion Group n0n Leaks 220MB It Claims Is Samsung Data (2026.11.20): https://dailysecurityreview.com/cyber-security/extortion-group-n0n-leaks-220mb-it-claims-is-samsung-data/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
