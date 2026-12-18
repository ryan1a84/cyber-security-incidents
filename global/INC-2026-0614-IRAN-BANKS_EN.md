# [Incident Record] Four Iranian banks (Melli, Tejarat, Saderat, Export Development Bank, Iran)

> Summary: Card and mobile banking down for more than 6 days. Attack on communications infrastructure shared by four banks, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0614-IRAN-BANKS |
| Target | Four Iranian banks (Melli, Tejarat, Saderat, Export Development Bank, Iran) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 6.14 |
| Type | Service outage |
| Damage | Card and mobile banking down for more than 6 days |
| Cause | Attack on communications infrastructure shared by four banks, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Availability (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Communications infrastructure shared by four major Iranian banks was attacked, halting card, mobile and internet banking for nearly a week [Official].
- Authorities said customer information was not accessed or deleted [Official].
- A single shared infrastructure stopped several banks at once. This is worth comparing with Korea's dependence on VANs and shared networks [Inferred].

## 2. Attack Techniques

- On June 14, the banks' coordination council said communications infrastructure shared by four banks was attacked, halting some services, and that customer information was not accessed or deleted. [Official] ([Dawn (Reuters), Iran says limited cyberattack disrupts services at four banks, state media says (2026.6)](https://www.dawn.com/news/2007771))
- Through June 19, mobile and internet banking and card transfers were mostly down for 6 consecutive days, and lines formed at branches. [Reported] ([intellinews, Iran's four major banks face sixth day of service hacks (2026.6)](https://www.intellinews.com/iran-s-four-major-banks-face-sixth-day-of-service-hacks-449721/))
- A group called 'Black Wolves' claimed responsibility on Telegram, but authorities did not confirm it. [Claimed] ([intellinews, Iran's four major banks face sixth day of service hacks (2026.6)](https://www.intellinews.com/iran-s-four-major-banks-face-sixth-day-of-service-hacks-449721/))
- Iran's Cyber Command acknowledged the attack and took down some services such as cards to prevent the damage from spreading. [Official] ([Cyber Daily, Islamic Republic confirms banking infrastructure cyber incident (2026.6)](https://www.cyberdaily.au/security/13808-islamic-republic-confirms-banking-infrastructure-cyber-incident))
- Residents reported that electronic payments at Tehran restaurants and stores stopped. [Reported] ([Cyber Daily, Islamic Republic confirms banking infrastructure cyber incident (2026.6)](https://www.cyberdaily.au/security/13808-islamic-republic-confirms-banking-infrastructure-cyber-incident))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Dawn (Reuters), intellinews, Cyber Daily, cm-alliance June 2026 incident roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Treat communications and payment relay infrastructure shared by multiple banks as a single point of failure and separate/duplicate it.
- **Emergency operations:** Rehearse in advance a bypass path that keeps at least card authorization alive even if the shared infrastructure stops.

## References

- Dawn (Reuters), Iran says limited cyberattack disrupts services at four banks, state media says (2026.6.14): https://www.dawn.com/news/2007771
- intellinews, Iran's four major banks face sixth day of service hacks (2026.6.19): https://www.intellinews.com/iran-s-four-major-banks-face-sixth-day-of-service-hacks-449721/
- Cyber Daily, Islamic Republic confirms banking infrastructure cyber incident (2026.6.25): https://www.cyberdaily.au/security/13808-islamic-republic-confirms-banking-infrastructure-cyber-incident

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
