# [Incident Record] Flight Centre (travel, Australia)

> Summary: About 500,000 customer name records (CEO estimate), some passport information. Unauthorized access to an outsourced overseas accommodation booking system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1126-FLIGHT-CENTRE |
| Target | Flight Centre (travel, Australia) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.26 |
| Type | Supply chain |
| Damage | About 500,000 customer name records (CEO estimate), some passport information |
| Cause | Unauthorized access to an outsourced overseas accommodation booking system, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On November 26, the company disclosed suspicious activity in a third-party accommodation booking system in an Australian Securities Exchange (ASX) filing [Official].
- The CEO estimated about 500,000 customer name records were exposed. A very small portion also included passport information, email addresses, phone numbers and dates of birth, and in rare cases health and mobility assistance information [Reported].
- The booking system belongs to an overseas vendor shared by Flight Centre, Travel Associates, Cruiseabout and some independent travel agencies; the vendor's name was not disclosed [Reported].

## 2. Attack Techniques

- The breach occurred not in the company's own systems but in the systems of an outsourced accommodation booking vendor. [Official] ([Cyber Daily, Hacked: Flight Centre Travel Group discloses data breach (2026.11.26)](https://cyberdaily.au/security/14501-hacked-flight-centre-travel-group-discloses-data-breach-significant-number-of-customers-impacted))
- The intrusion method and attacker have not been identified, and Mandiant is assisting the investigation. [Reported] ([Cyber Daily, Hacked: Flight Centre Travel Group discloses data breach (2026.11.26)](https://cyberdaily.au/security/14501-hacked-flight-centre-travel-group-discloses-data-breach-significant-number-of-customers-impacted))
- No access to payment information such as cards or bank accounts has been confirmed. [Reported] ([eSecurity Planet, Flight Centre Data Breach: 500K Names Exposed, Passport Details at Risk (2026.11.26)](https://www.esecurityplanet.com/data-breach/news-flight-centre-data-breach-apac-australia/))
- Where we looked: Cyber Daily, eSecurity Planet, ChannelNews reports (based on the ASX filing).

## 3. Prevention Checkpoints

- **Outsourced booking system:** Reduce the scope and retention period of the company's customer data held by the outsourced vendor. (based on inferred path)
- **Outsourced processor logs:** Obtain records of lookups and extractions of the company's customer records at the vendor and review them for anomalies.
- **Passport information:** Do not leave passport numbers in the outsourced system after a booking is completed.

## References

- Cyber Daily, Hacked: Flight Centre Travel Group discloses data breach (2026.11.26): https://cyberdaily.au/security/14501-hacked-flight-centre-travel-group-discloses-data-breach-significant-number-of-customers-impacted
- eSecurity Planet, Flight Centre Data Breach: 500K Names Exposed, Passport Details at Risk (2026.11.26): https://www.esecurityplanet.com/data-breach/news-flight-centre-data-breach-apac-australia/
- ChannelNews, Flight Centre Data Breach Puts Millions Of Customer Records At Risk (2026.11.27): https://www.channelnews.com.au/flight-centre-data-breach-puts-millions-of-customer-records-at-risk/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
