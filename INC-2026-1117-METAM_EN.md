# [Incident Record] MetaM (메타엠) (customer service outsourced processor)

> Summary: 10 or more client companies. Access to customer service system admin functions.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1117-METAM |
| Target | MetaM (customer service outsourced processor) |
| Category | Domestic |
| Occurred | 11.12 |
| Disclosed | 11.17 |
| Type | Outsourced processor |
| Damage | 10 or more client companies |
| Cause | Access to customer service system admin functions |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- There are more than 200 client companies, and leaks were confirmed at 10 or more of them [Reported].
- Around 04:00 on November 12: Broke into the customer service system server and accessed admin functions
- 06:00 on November 12: Anomaly noticed due to a customer service outage
- About three weeks later: Samsung Fire & Marine Insurance, after being notified by MetaM of 'no leak', confirmed a leak through forensics

### Downstream/chain impact and follow-up notices

- 11.14: Client Bunjang (번개장터) also announced a possible leak of customer service records due to the breach of its customer service outsourced processor, and on the 16th, in its final investigation, said the attacker had accessed the admin functions of the customer service system on the processor's server in the early hours of the 12th and leaked 49 phone numbers of each agent's last call counterpart. [Reported]
- 11.15: Client Coinone (코인원) also announced that its customer service contractor's server was breached around 4 a.m. on the 12th, leaking names, resident registration numbers, account numbers, passwords, wallet addresses, TXIDs and other details customers had left during consultations. The scale is under investigation, and it said there were no signs of intrusion into its own account, trading or wallet systems. [Official/Reported]
- 11.17: Client Mega MGC Coffee (메가MGC커피) also said MetaM's server was attacked on 11.12 and confirmed the leak of contact details of 30 customers who had contacted its customer center. It said names, consultation content and payment information were not included. [Reported]
- 11.30: Client Crevers (크레버스) also announced that 16 mobile phone numbers of customers who called its customer center were leaked due to the breach of MetaM's customer service system. [Reported]
- 12.11: Greenpeace also announced that the mobile phone numbers of 15 donors were leaked in the MetaM hack; it had used MetaM in 2024 for calls about increasing donations. The consultation history had not been destroyed for more than two years after the outsourcing ended. [Reported]

## 2. Attack Techniques

- Using the admin functions, the attacker extracted the phone number of each agent's last call counterpart. [Reported] ([iNews24 (아이뉴스24), Mega Coffee customer data leaked… hacking fallout spreads after Bunjang (2026.11.17)](https://inews24.com/view/2026938))
- MetaM is an AI contact center (AICC) company and even stored resident registration numbers and accounts received during consultations. [Reported] ([Business Watch (비즈니스워치), Coinone customer service outsourced processor MetaM hacked (2026.11.16)](https://news.bizwatch.co.kr/article/mobile/2026/11/16/0023))
- It reported the breach to KISA at 03:44 on November 13. [Reported] ([ZDNet Korea, MetaM (2026.11.17)](https://zdnet.co.kr/view?no=20261117221104))
- It isolated the suspected server, separated the development server network and changed admin account passwords. [Official] ([ZDNet Korea, MetaM (2026.11.17)](https://zdnet.co.kr/view?no=20261117221104))
- Mega Coffee changed server and DB passwords in case account information was exposed. [Reported] ([iNews24, Mega Coffee customer data leaked… hacking fallout spreads after Bunjang (2026.11.17)](https://inews24.com/view/2026938))

## 3. Prevention Checkpoints

- **Customer service admin functions:** Separate the customer service system's admin functions so they cannot be reached from outside.
- **Outsourced processor notices:** Do not rely on an outsourced processor's 'no leak' notice alone; confirm with your own forensics.
- **Consultation records:** Do not keep resident registration numbers or accounts received during consultations in the customer service system.

## References

- ZDNet Korea, MetaM (2026.11.17): https://zdnet.co.kr/view?no=20261117221104
- iNews24, Mega Coffee customer data leaked… hacking fallout spreads after Bunjang (2026.11.17): https://inews24.com/view/2026938
- Business Watch, Coinone customer service outsourced processor MetaM hacked (2026.11.16): https://news.bizwatch.co.kr/article/mobile/2026/11/16/0023
- SBS Biz, Coinone customer data leaked… even passwords and resident registration numbers hit by hack (2026.11.15): https://biz.sbs.co.kr/amp/article/20000346463
- iNews24, [Exclusive] Mega Coffee customer data leaked… hacking fallout spreads after Bunjang (2026.11.17): https://inews24.com/view/2026938
- Dailysecu (데일리시큐), Crevers leaks personal data in hack of customer service outsourcing company MetaM… damage spreads to education sector (2026.12.1): https://www.dailysecu.com/news/articleView.html?idxno=209861
- Dailysecu, Greenpeace also hit by MetaM hack… consultation history remained more than two years after outsourcing ended (2026.12.13): https://www.dailysecu.com/news/articleView.html?idxno=210214

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 · 3.8 · 4.5
