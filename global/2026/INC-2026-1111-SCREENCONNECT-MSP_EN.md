# [Incident Record] MSPs via ConnectWise ScreenConnect (multiple countries)

> Summary: 47 organizations via 6 MSPs, 286+ endpoints. Malicious clients deployed through MSP remote management tools; initial path not determined.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1111-SCREENCONNECT-MSP |
| Target | MSPs via ConnectWise ScreenConnect (multiple countries) |
| Category | Overseas |
| Occurred | 11.11 |
| Disclosed | 11.11 |
| Type | Supply chain |
| Damage | 47 organizations via 6 MSPs, 286+ endpoints |
| Cause | Malicious clients deployed through MSP remote management tools; initial path not determined |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Huntress found the attack on November 11, and ConnectWise issued a security notice that night [Official].
- 286 or more endpoints at 47 organizations were affected via 6 MSPs, and the numbers were growing [Reported].
- As a precaution, ConnectWise disabled 5 third-party extensions in about 400 partner environments [Official].

## 2. Attack Techniques

- The ScreenConnect Run Command feature was used to install attacker-controlled ScreenConnect clients on endpoints managed by MSPs. [Reported] ([BleepingComputer, Active ScreenConnect attacks breach MSPs, impact dozens of organizations (2026.11.11)](https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations))
- ConnectWise confirmed unauthorized access to partner accounts and suspected abuse of third-party extensions (Labtech Plus, RMM Plus, etc.). [Official] ([BleepingComputer, Active ScreenConnect attacks breach MSPs, impact dozens of organizations (2026.11.11)](https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations))
- Huntress pointed toward stolen credentials or hijacked operator sessions. The initial path has not been determined. [Reported] ([BleepingComputer, Active ScreenConnect attacks breach MSPs, impact dozens of organizations (2026.11.11)](https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations))

## 3. Prevention Checkpoints

- **MSP remote management:** Apply MFA to MSP remote management accounts and allow only approved extensions. (based on inferred path)
- **Command execution monitoring:** Review Run Command history and detect installation of new remote clients.
- **Client organizations:** Limit the scope of remote access coming in through MSP tools to what the contract covers.

## References

- BleepingComputer, Active ScreenConnect attacks breach MSPs, impact dozens of organizations (2026.11.11): https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
