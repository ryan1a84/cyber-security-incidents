# [Incident Record] CenterPoint Energy (USA)

> Summary: US electricity and gas company confirms theft of customer information in an 8-K. Attacker claims to have scraped 7.49 million records from a public API.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0915-CENTERPOINT |
| Target | CenterPoint Energy (USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 9.15 |
| Type | Data leak |
| Damage | Some customers' personal data stolen (7.49 million records claimed) |
| Cause | Breach of an externally exposed system; bulk querying of a public API claimed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- CenterPoint Energy supplies electricity and gas to about 7 million customers in Texas, Indiana and elsewhere. In an SEC 8-K, the company confirmed that some customers' personal data was taken through an externally exposed system [Official], and the attacker claimed 7.49 million records and released data [Claimed]. Electricity and gas supply were not affected [Official].

## 2. Attack Techniques

- In an SEC 8-K, the company stated that a third party took some customers' personal data through an externally exposed system. [Official] ([BleepingComputer, CenterPoint Energy confirms customer data stolen in cyberattack (2026.9)](https://www.bleepingcomputer.com/news/security/centerpoint-energy-confirms-customer-data-stolen-in-cyberattack/))
- The attacker claimed to have collected the data by feeding millions of IDs in sequence into a public API with no automation blocking such as rate limits or a WAF. [Claimed] ([BleepingComputer, CenterPoint Energy confirms customer data stolen in cyberattack (2026.9)](https://www.bleepingcomputer.com/news/security/centerpoint-energy-confirms-customer-data-stolen-in-cyberattack/))
- Items claimed by the attacker are names, phone numbers, addresses, account numbers, billed amounts and partial SSNs; the company did not disclose the count or items. [Claimed] ([Privacy Guides, Data Breach Roundup (Sep 11 - 17, 2026) (2026.9)](https://www.privacyguides.org/news/2026/09/18/data-breach-roundup-sep-11-17-2026/))
- A class action complaint states the breach period as August 17 to September 1. [Reported] ([BleepingComputer, CenterPoint Energy confirms customer data stolen in cyberattack (2026.9)](https://www.bleepingcomputer.com/news/security/centerpoint-energy-confirms-customer-data-stolen-in-cyberattack/))

## 3. Prevention Checkpoints

- **Customer lookup API:** Check object-level authorization (BOLA) to ensure only the requesting user's own data is returned. (based on inferred path)
- **Rate limiting:** Block and alert when sequential ID lookups concentrate from one source. (based on inferred path)

## References

- BleepingComputer, CenterPoint Energy confirms customer data stolen in cyberattack (2026.9.15): https://www.bleepingcomputer.com/news/security/centerpoint-energy-confirms-customer-data-stolen-in-cyberattack/
- Privacy Guides, Data Breach Roundup (Sep 11 - 17, 2026) (2026.9.18): https://www.privacyguides.org/news/2026/09/18/data-breach-roundup-sep-11-17-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
