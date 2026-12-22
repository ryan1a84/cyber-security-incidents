# [Incident Record] Korean Air (대한항공) and Asiana Airlines (아시아나) (Amadeus (아마데우스))

> Summary: Reservation information including booking numbers of the two airlines, scale undisclosed. Unauthorized access using Amadeus system account login credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1023-AMADEUS-KAL-ASIANA |
| Target | Korean Air and Asiana Airlines (Amadeus) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.23 |
| Type | Supply chain (outsourced processor) |
| Damage | Reservation information including booking numbers of the two airlines, scale undisclosed |
| Cause | Unauthorized access using Amadeus system account login credentials |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Unauthorized access using Amadeus system account login credentials
- 10.20 22:44 Amadeus officially notified Korean Air [Reported]
- Occurrence estimated between 2023.8 and 2026.9, under investigation [Reported]
- No sign of breach of the airlines' own DBs; payment information not included [Official]

### Downstream/chain impact and follow-up notices

- 11.4: Travel agency NH Nonghyup Travel (NH농협여행) also announced signs that some customers' airline booking numbers (PNR) were leaked from the Amadeus system. Whether its own customers are included is being checked. [Reported]
- 11.16: Topas Travel Information (토파스여행정보), NH Nonghyup Travel and Very Good Tour (참좋은여행) also announced leaks of airline reservation information originating from Amadeus in November, and Hyundai Dream Tour (현대드림투어), which uses the Topas system, notified that passport numbers were also included. [Reported]
- 11.16: Corporate travel agency Hyundai Dream Tour also notified affected customers by individual email that customers' English names, passport numbers, mileage numbers, emails and mobile phone numbers were exposed as a result of the Amadeus incident (estimated leak period 2023.8.10–2026.10.23). [Reported]
- November: Very Good Tour also announced signs of a leak of reservation customer information due to the Amadeus breach. [Reported]

## 2. Attack Techniques

- The industry raised the possibility that security procedures such as multi-factor authentication (MFA) did not work properly. [Inferred] ([ZDNet Korea (지디넷코리아), Korean Air and Asiana IT vendor was the 'hole' (2026.10.24)](https://zdnet.co.kr/view?no=20261024111553))
- Amadeus has blocked the unauthorized account and is conducting dark web monitoring. [Reported] ([ZDNet Korea, Korean Air and Asiana IT vendor was the 'hole' (2026.10.24)](https://zdnet.co.kr/view?no=20261024111553))
- The method of credential theft, the target system and the attacker were not disclosed. [Reported] ([Korea Times, Korean Air breach exposes blind spot (2026.10.25)](https://www.koreatimes.co.kr/business/companies/20261025/korean-air-breach-exposes-blind-spot-in-airline-cybersecurity))

## 3. Prevention Checkpoints

- **Outsourced reservation accounts:** Regularly reconcile Amadeus access accounts and block unnecessary ones.
- **Outsourced processor MFA:** Verify that MFA is actually enforced on reservation system account logins. (based on inferred path)
- **Outsourced processor logs:** Obtain records of queries on your own reservations from the outsourced processor and review anomalous queries.

## References

- Money Today (머니투데이), Personal data leaked from Korean Air and Asiana vendor (Roundup 2) (2026.10.23): https://www.mt.co.kr/article/2026102321373246777
- ZDNet Korea, Korean Air and Asiana confirm personal data leak… IT vendor was the 'hole' (2026.10.24): https://zdnet.co.kr/view?no=20261024111553
- Korea Times, Korean Air leak via Amadeus: https://www.koreatimes.co.kr/business/companies/20261025/korean-air-breach-exposes-blind-spot-in-airline-cybersecurity
- Digital Daily (디지털데일리), [Exclusive] NH Nonghyup Travel also leaks airline booking numbers… aftermath of the Amadeus breach (2026.11.4): https://m.ddaily.co.kr/page/view/2026110418275818955
- Money Today (English), [Exclusive] Amadeus data breach sparks widespread exposure of airline booking information (2026.11.16): https://www.mt.co.kr/index.php/en/industry/2026/11/16/2026111608213741937
- SBS Biz, Travel industry on alert from Amadeus… signs of passport information and other data leaked (2026.11.16): https://biz.sbs.co.kr/amp/article/20000346661
- Money Today, [Exclusive] Amadeus data breach sparks widespread exposure of airline booking information (2026.11.16): https://www.mt.co.kr/index.php/en/industry/2026/11/16/2026111608213741937

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8 and 4.5
