# [Incident Record] ENGIE (France)

> Summary: French customers' contact details, contract information and metering point numbers. Abnormal queries in an external marketing tool used by a sales partner.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1023-ENGIE |
| Target | ENGIE (France) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 10.23 |
| Type | Supply chain |
| Damage | French customers' contact details, contract information and metering point numbers |
| Cause | Abnormal queries in an external marketing tool used by a sales partner |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- ENGIE informed customers that an external sales and marketing tool used by a sales partner was breached and French customer data was exfiltrated [Official].
- It said names, postal and email addresses, phone numbers, contract information and metering point (PDL) numbers were included, but no banking information [Official]. The number of people is undisclosed.

## 2. Attack Techniques

- ENGIE said the scope was limited to a third-party tool for prospecting and sales, and that its internal IT systems were safe. [Official] ([SC Media, Engie confirms customer data breach via marketing platform (2026.10)](https://www.scworld.com/brief/engie-confirms-customer-data-breach-via-marketing-platform))
- A December report said an individual salesperson linked to the partner used legitimate access and ChatGPT to extract customer records in bulk, but ENGIE did not confirm this. [Reported] ([Cyberattaque.org, ENGIE: a salesperson suspected of massive data theft with ChatGPT (ENGIE : un commercial soupçonné d'un vol massif de données avec ChatGPT) (2026.12)](https://www.cyberattaque.org/engie-vol-massif-donnees-clients-chatgpt-swapp/))
- The intrusion method and vulnerability type are officially undisclosed. Where we looked: SC Media, Cyberattaque.org, security media search. [Reported] ([SC Media, Engie confirms customer data breach via marketing platform (2026.10)](https://www.scworld.com/brief/engie-confirms-customer-data-breach-via-marketing-platform))

## 3. Prevention Checkpoints

- **Partner tools:** Bind sales partner accounts so they can only query their assigned regions and customers, and set query volume limits.
- **Anomalous queries:** Detect and immediately block accounts that sweep customers across wide regions in a short time.

## References

- SC Media, Engie confirms customer data breach via marketing platform (2026.10.27): https://www.scworld.com/brief/engie-confirms-customer-data-breach-via-marketing-platform
- Cyberattaque.org, ENGIE: a salesperson suspected of massive data theft with ChatGPT (ENGIE : un commercial soupçonné d'un vol massif de données avec ChatGPT) (2026.12.11): https://www.cyberattaque.org/engie-vol-massif-donnees-clients-chatgpt-swapp/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
