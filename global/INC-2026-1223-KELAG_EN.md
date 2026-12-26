# [Incident Record] Kelag (power utility, Austria)

> Summary: Data of up to 240,000 customers; bank details of 121. Cyberattack on its website, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-KELAG |
| Target | Kelag (power utility, Austria) |
| Category | Overseas |
| Occurred | 12.20 |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | Data of up to 240,000 customers; bank details of 121 |
| Cause | Cyberattack on its website, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Kelag, the utility of Austria's Carinthia, disclosed on Dec 23 a cyberattack that may have exposed data of up to 240,000 customers. [Reported]
- It contacted 121 customers whose bank details were stolen. Customer portals were taken offline briefly and restored, and energy supply was not affected. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Anadolu, Cyberattack on Austrian energy firm Kelag may affect 240,000 customer records (2026.12)](https://aa.com.tr/en/asia-pacific/cyberattack-on-austrian-energy-firm-kelag-may-affect-240-000-customer-records/4169131))
- Where we looked: Anadolu, BornCity.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with alerts on bulk queries and downloads from customer databases and reissue of external accounts and sessions.
- **Block bulk lookups:** Put per-account limits and sequential-lookup detection on query pages and APIs to stop automated harvesting.
- **Phishing notice:** Tell affected customers which fields leaked and where to report suspicious contacts.

## References

- Anadolu, Cyberattack on Austrian energy firm Kelag may affect 240,000 customer records (2026.12.23): https://aa.com.tr/en/asia-pacific/cyberattack-on-austrian-energy-firm-kelag-may-affect-240-000-customer-records/4169131
- BornCity, Sicherheits-News Sammelbeitrag (2026.12.24): https://borncity.com/blog/2026/12/24/sicherheits-news-sammelbeitrag-zum-24-12-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
