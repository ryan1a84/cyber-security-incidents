# [Incident Record] Airlines via Amadeus (Japan, Hong Kong, Singapore, Malaysia)

> Summary: About 92,000 JAL customers, about 53,000 Cathay and about 46,000 Singapore Airlines records, some passports. Vulnerability in the booking display environment; login credentials of Amadeus system accounts abused.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1029-AMADEUS-ASIA-AIRLINES |
| Target | Airlines via Amadeus (Japan, Hong Kong, Singapore, Malaysia) |
| Category | Overseas |
| Occurred | 2023.8.10–2026.9.23 (access period per JAL) |
| Disclosed | 10.29 |
| Type | Supply chain |
| Damage | About 92,000 JAL customers, about 53,000 Cathay and about 46,000 Singapore Airlines records, some passports |
| Cause | Vulnerability in the booking display environment; login credentials of Amadeus system accounts abused |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On October 29, JAL announced a leak of customer information via its IT outsourced processor Amadeus. Of about 92,000 people, about 2,000 also had passport numbers, nationality, contact details and mileage numbers exposed [Reported].
- ANA, Cathay Pacific (about 53,000 records), Singapore Airlines (about 46,000 records) and Malaysia Airlines then also disclosed damage. Damage to Korean airlines is kept separately in a domestic record (INC-2026-1023-AMADEUS-KAL-ASIANA) [Reported].
- Per JAL, the unauthorized access period was 2023.8.10–2026.9.23, and Amadeus notified JAL on October 23. No card or payment information was involved [Reported].

## 2. Attack Techniques

- Amadeus said it found a vulnerability in its booking display environment on October 1. [Reported] ([BleepingComputer, Japan Airlines suffers third-party data breach exposing passenger info (2026.10.29)](https://bleepingcomputer.com/news/security/japan-airlines-suffers-third-party-data-breach-exposing-passenger-info))
- Cathay said the attacker used login credentials assigned to an Amadeus system account. [Reported] ([The Record, Asian airlines announce data breach after IT provider incident (2026.11.4)](https://therecord.media/asian-airlines-announce-data-breach-it-provider-incident))
- Amadeus said it fixed the vulnerability and strengthened monitoring but did not disclose the total number of affected airlines or people. [Official] ([The Record, Asian airlines announce data breach after IT provider incident (2026.11.4)](https://therecord.media/asian-airlines-announce-data-breach-it-provider-incident))
- Amadeus said there was no indication that this vulnerability was used for ransomware. [Official] ([The Record, Asian airlines announce data breach after IT provider incident (2026.11.4)](https://therecord.media/asian-airlines-announce-data-breach-it-provider-incident))

## 3. Prevention Checkpoints

- **Outsourced reservation accounts:** Obtain from the PSS outsourced processor a list of system accounts that query your data and whether MFA is applied, and verify them. (based on inferred path)
- **Outsourced processor logs:** Obtain records of bulk lookups of your PNRs from the outsourced processor and check for anomalies.
- **PNR replacement:** Change exposed booking reference numbers and warn affected customers about phishing.

## References

- BleepingComputer, Japan Airlines suffers third-party data breach exposing passenger info (2026.10.29): https://bleepingcomputer.com/news/security/japan-airlines-suffers-third-party-data-breach-exposing-passenger-info
- The Record, Asian airlines announce data breach after IT provider incident (2026.11.4): https://therecord.media/asian-airlines-announce-data-breach-it-provider-incident

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
