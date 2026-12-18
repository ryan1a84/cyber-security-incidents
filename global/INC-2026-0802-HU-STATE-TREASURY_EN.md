# [Incident Record] Hungarian State Treasury Magyar Államkincstár (agricultural and rural development paying agency, Hungary)

> Summary: Files on employee PCs encrypted in the network of the agricultural subsidy paying agency. Announced no evidence of customer data leakage.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0802-HU-STATE-TREASURY |
| Target | Hungarian State Treasury Magyar Államkincstár (agricultural and rural development paying agency, Hungary) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 8.2 |
| Type | Ransomware |
| Damage | Files on employee PCs encrypted; agricultural payment e-services restricted |
| Cause | Attack on part of the IT infrastructure; presumed to originate from Russian servers |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Hungarian State Treasury confirmed to local media on August 2 that part of its IT infrastructure had been hit by a cyberattack [Official].
- Damage was concentrated in the network of the national paying agency that disburses agricultural and rural development funds, and some e-services operated in restricted mode [Official].
- The National Cyber Security Center supported the response, and the incident was reported to data protection authority NAIH [Official].

## 2. Attack Techniques

- Files on some employee PCs were encrypted, and the affected servers were disconnected from the network. [Official] ([Daily News Hungary, Cyberattack on the Hungarian State Treasury (2026.8)](https://dailynewshungary.com/cyberattack-state-treasury-russia-servers/))
- Initial analysis indicated the attack came from Russian servers, but the attacker was not named. [Official] ([Daily News Hungary, Cyberattack on the Hungarian State Treasury (2026.8)](https://dailynewshungary.com/cyberattack-state-treasury-russia-servers/))
- Comparitech counted this case as a ransomware attack on a government agency confirmed in August. [Reported] ([Comparitech, August 2026 ransomware roundup (2026.8)](https://www.comparitech.com/news/ransomware-roundup-august-2026/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Daily News Hungary (citing the Treasury's statement), Comparitech August ransomware roundup, cm-alliance August roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** For business networks connected externally, such as subsidy payments, start by checking external access devices and admin accounts.
- **Limiting damage:** Separate payment servers from the employee PC network so encryption does not spread.

## References

- Daily News Hungary, Cyberattack on the Hungarian State Treasury, presumed to come via Russian servers (2026.8.3): https://dailynewshungary.com/cyberattack-state-treasury-russia-servers/
- Comparitech, Ransomware roundup: August 2026 (2026.8 tally): https://www.comparitech.com/news/ransomware-roundup-august-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
