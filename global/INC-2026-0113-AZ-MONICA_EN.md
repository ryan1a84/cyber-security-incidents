# [Incident Record] AZ Monica Hospital (Belgium)

> Summary: All servers shut down, scheduled surgeries canceled, 7 critical patients transferred. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0113-AZ-MONICA |
| Target | AZ Monica Hospital (Belgium) |
| Category | Overseas |
| Occurred | 1.13 |
| Disclosed | 1.13 |
| Type | Service outage |
| Damage | All servers shut down, scheduled surgeries canceled, 7 critical patients transferred |
| Cause | Cyberattack, path and type undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- AZ Monica Hospital in Antwerp, Belgium (Antwerp and Deurne campuses) was hit by a cyberattack on January 13 and disconnected all servers [Reported]. All scheduled surgeries were canceled and the emergency department ran at reduced capacity.

## 2. Attack Techniques

- System damage was confirmed at 6:32 a.m. and all servers were preemptively shut down. [Reported] ([BleepingComputer, Belgian hospital AZ Monica shuts down servers after cyberattack (2026.1)](https://www.bleepingcomputer.com/news/security/belgian-hospital-az-monica-shuts-down-servers-after-cyberattack/amp/))
- All scheduled procedures were canceled, the emergency department ran at reduced capacity, and the emergency and critical care transport teams (MUG, PIT) were halted. [Reported] ([BleepingComputer, Belgian hospital AZ Monica shuts down servers after cyberattack (2026.1)](https://www.bleepingcomputer.com/news/security/belgian-hospital-az-monica-shuts-down-servers-after-cyberattack/amp/))
- 7 critical patients were moved to other hospitals with the help of the Red Cross, and admissions were handled on paper. [Reported] ([BleepingComputer, Belgian hospital AZ Monica shuts down servers after cyberattack (2026.1)](https://www.bleepingcomputer.com/news/security/belgian-hospital-az-monica-shuts-down-servers-after-cyberattack/amp/))
- Local media reported a ransom demand, but the hospital and prosecutors did not confirm it. [Reported] ([BleepingComputer, Belgian hospital AZ Monica shuts down servers after cyberattack (2026.1)](https://www.bleepingcomputer.com/news/security/belgian-hospital-az-monica-shuts-down-servers-after-cyberattack/amp/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: BleepingComputer, CERT-EU Cyber Brief 26-02, cm-alliance January roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking remote access (VPN), externally exposed servers and admin accounts.
- **Switching to manual operations:** Regularly drill manual procedures to continue admissions, prescriptions and transfers during IT outages.

## References

- BleepingComputer, Belgian hospital AZ Monica shuts down servers after cyberattack (2026.1): https://www.bleepingcomputer.com/news/security/belgian-hospital-az-monica-shuts-down-servers-after-cyberattack/amp/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
