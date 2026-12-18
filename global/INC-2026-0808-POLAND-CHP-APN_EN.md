# [Incident Record] Small Polish combined heat and power plant (OT attack via private APN, Poland)

> Summary: Intrusion via private APN into the OT network of a small CHP plant supplying heat to 50,000 people. Steam turbine stopped.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0808-POLAND-CHP-APN |
| Target | Small Polish combined heat and power plant (OT attack via private APN, Poland) |
| Category | Overseas |
| Occurred | 2025.12.29 |
| Disclosed | 8.8 |
| Type | OT attack |
| Damage | Steam turbine and process water treatment equipment stopped, brief outage |
| Cause | Direct access to the OT network due to a private APN misconfiguration |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On August 8, CERT Polska published a follow-up report on the December 2025 attack on Poland's energy sector [Official].
- Separately from the large CHP plant in the January report, it newly disclosed that a small CHP plant supplying heat to 50,000 residents was attacked on the same day [Official].
- The operator responded quickly, so the outage was brief and heat supply was not interrupted [Official].

## 2. Attack Techniques

- The attacker entered the OT network via a private APN (a carrier's private mobile network), and CERT Polska said this is the first case of this path being used in a real attack. [Official] ([CERT Polska, Energy sector incident follow-up report (2026.8)](https://cert.pl/en/posts/2026/08/incident-follow-up-report-energy-sector-2025/))
- The cause was a misconfiguration allowing any devices within the private APN to communicate with one another, which it said is a common configuration in and outside Poland. [Official] ([CERT Polska, Energy sector incident follow-up report (2026.8)](https://cert.pl/en/posts/2026/08/incident-follow-up-report-energy-sector-2025/))
- The steam turbine and process water treatment equipment stopped, cutting off combined heat and power generation. [Official] ([CERT Polska, Energy sector incident follow-up report (2026.8)](https://cert.pl/en/posts/2026/08/incident-follow-up-report-energy-sector-2025/))
- Foreign media reported it as the work of Russia-linked Electrum, but the CERT Polska page did not address attribution. [Reported] ([CERT Polska, Energy sector incident follow-up report (2026.8)](https://cert.pl/en/posts/2026/08/incident-follow-up-report-energy-sector-2025/))

## 3. Prevention Checkpoints

- **Private APN:** For OT networks using LTE routers and remote terminals, configure with the carrier to block device-to-device communication within the APN and allow only permitted devices to connect.
- **Catch it earlier:** Separately log OT connections arriving over mobile lines and receive alerts on PLC operating mode changes.
- **Damage reduction:** Regularly drill procedures for switching to manual operation when turbines or water treatment stop.

## References

- CERT Polska, Incident follow-up report: energy sector 2025 (2026.8.8): https://cert.pl/en/posts/2026/08/incident-follow-up-report-energy-sector-2025/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
