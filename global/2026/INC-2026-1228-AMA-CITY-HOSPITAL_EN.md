# [Incident Record] Ama City Hospital (municipal hospital, via maintenance line, Aichi, Japan)

> Summary: Network settings taken; insurance checks and card payment down; no patient data leak found. Network management zone entered over a maintenance line.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-AMA-CITY-HOSPITAL |
| Target | Ama City Hospital (municipal hospital, via maintenance line, Aichi, Japan) |
| Category | Overseas |
| Occurred | 12.25 |
| Disclosed | 12.28 |
| Type | Supply chain |
| Damage | Network settings taken; insurance checks and card payment down; no patient data leak found |
| Cause | Network management zone entered over a maintenance line |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.25 17:10: Network monitoring raised an alert, and the maintenance line was cut at 18:07. [Reported]
- 12.28: The city announced it. There is no sign of entry to the medical record zone. [Reported]

## 2. Attack Techniques

- A third party came in over the maintenance line and took network device settings. [Reported] ([Security Measures Lab, Ama City Hospital network access (Japanese) (2026.12.28)](https://rocket-boys.co.jp/security-measures-lab/ama-city-hospital-network-access-20261228/))
- Where we looked: Security Measures Lab. The city and hospital notices were not read directly.

## 3. Prevention Checkpoints

- **Maintenance lines:** Keep them closed and open them only for scheduled work.
- **Device settings:** Once settings leak, change all device passwords and VPN keys.

## References

- Security Measures Lab, Ama City Hospital network access (Japanese) (2026.12.28): https://rocket-boys.co.jp/security-measures-lab/ama-city-hospital-network-access-20261228/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
