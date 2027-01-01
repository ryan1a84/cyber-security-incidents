# [Incident Record] Nutex Health (hospital operator, US)

> Summary: Data exfiltrated from servers of a hospital company operating 28 facilities in 12 states. SEC filing; whether patient data is included is under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0824-NUTEX-HEALTH |
| Target | Nutex Health (hospital operator, US) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 8.24 |
| Type | Ransomware |
| Damage | Unauthorized access to and exfiltration of server data; items under investigation |
| Cause | External intrusion; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- In an SEC filing, Nutex Health said some data on company servers was accessed and exfiltrated by a third party [Official].
- It said that as of August 24 there was no material impact on operations or financial reporting systems [Official].

## 2. Attack Techniques

- It detected the intrusion, activated its response plan, brought in an external forensics firm to block the activity, and notified law enforcement. [Official] ([BleepingComputer, Nutex Health data stolen in cyberattack (2026.8)](https://www.bleepingcomputer.com/news/security/hospital-operator-nutex-health-says-data-stolen-in-cyberattack/))
- Which of patient, employee, medical staff, financial information or intellectual property was taken is still being determined. [Official] ([BleepingComputer, Nutex Health data stolen in cyberattack (2026.8)](https://www.bleepingcomputer.com/news/security/hospital-operator-nutex-health-says-data-stolen-in-cyberattack/))
- Comparitech counted it as a victim of The Gentlemen ransomware. [Reported] ([Comparitech, August 2026 ransomware roundup (2026.8)](https://www.comparitech.com/news/ransomware-roundup-august-2026/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BleepingComputer (citing the SEC filing), Comparitech August roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Hospital operators should first review remote access devices, admin accounts and bulk server exfiltration paths.
- **Damage reduction:** Separate patient data servers from office servers so the scope of exfiltration can be determined quickly.

## References

- BleepingComputer, Hospital operator Nutex Health says data stolen in cyberattack (2026.8.25): https://www.bleepingcomputer.com/news/security/hospital-operator-nutex-health-says-data-stolen-in-cyberattack/
- Comparitech, Ransomware roundup: August 2026 (2026.8 tally): https://www.comparitech.com/news/ransomware-roundup-august-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
