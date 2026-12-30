# [Incident Record] Euskadiko Kirol Portuak EKP (Tritón water and power network, Spain)

> Summary: Prepaid water and power payments down at Orio, Getaria and other marinas; leak unconfirmed. Cyberattack on the equipment operator; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-BASQUE-PORTS-EKP |
| Target | Euskadiko Kirol Portuak EKP (Tritón water and power network, Spain) |
| Category | Overseas |
| Occurred | 12.21 |
| Disclosed | 12.28 |
| Type | Supply chain |
| Damage | Prepaid water and power payments down at Orio, Getaria and other marinas; leak unconfirmed |
| Cause | Cyberattack on the equipment operator; method undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.21: The company running the remote-controlled equipment was attacked. It told EKP on 12.22. [Reported]
- Prepaid balances showed zero. EKP opened water and power for use without cards. [Reported]

## 2. Attack Techniques

- The attack came through the operator. Its name and the intrusion method are undisclosed. [Reported] ([DonostiTik, EKP confirms cyberattack took down Tritón network (2026.12.28)](https://www.donostitik.com/ekp-confirma-que-un-ciberataque-provoco-la-caida-de-la-red-triton-en-los-puertos-deportivos-vascos/))
- Where we looked: DonostiTik, Datos Filtrados.

## 3. Prevention Checkpoints

- **Remote equipment:** Keep a manual mode so water and power work on site when the vendor's server is down.

## References

- DonostiTik, EKP confirms cyberattack took down Tritón network (2026.12.28): https://www.donostitik.com/ekp-confirma-que-un-ciberataque-provoco-la-caida-de-la-red-triton-en-los-puertos-deportivos-vascos/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
