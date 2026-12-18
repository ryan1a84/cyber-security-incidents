# [Incident Record] Foxconn North America plants (Taiwan)

> Summary: Cyberattack on some North American plants; production being normalized. Claimed theft of 8TB; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0512-FOXCONN-NA |
| Target | Foxconn North America plants (Taiwan) |
| Category | Overseas |
| Occurred | Undisclosed (Nitrogen claim 5.11) |
| Disclosed | 5.12 |
| Type | Ransomware |
| Damage | Some North American plants affected; claimed theft of 8TB |
| Cause | Intrusion path undisclosed; Nitrogen ransomware claim |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Nitrogen ransomware listed Foxconn on its leak site on May 11, and Foxconn confirmed on May 12 that some North American plants were attacked [Official]. It did not confirm whether customer data was leaked [Reported].

## 2. Attack Techniques

- A Foxconn spokesperson said some North American plants were attacked and the affected plants were resuming normal production. [Official] ([The Register, Foxconn confirms cyberattack after Nitrogen claims Apple, Nvidia data theft (2026.05.12)](https://www.theregister.com/cyber-crime/2026/05/12/foxconn-confirms-cyberattack-after-nitrogen-claims-apple-nvidia-data-theft/5239144))
- Nitrogen claimed it took 8TB and more than 11 million files, including drawings and documents related to Apple, Nvidia, Intel, Google and Dell. [Claimed] ([The Register, Foxconn confirms cyberattack after Nitrogen claims Apple, Nvidia data theft (2026.05.12)](https://www.theregister.com/cyber-crime/2026/05/12/foxconn-confirms-cyberattack-after-nitrogen-claims-apple-nvidia-data-theft/5239144))
- Researchers who examined the published samples found that some files contained hardware schematics and component information. [Reported] ([Industrial Cyber, Ransomware attacks on West Pharmaceutical and Foxconn (2026.05.14)](https://industrialcyber.co/manufacturing/ransomware-attacks-on-west-pharmaceutical-and-foxconn-highlight-growing-cyber-risks-to-manufacturing-sector/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: The Register, Industrial Cyber.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review external access devices at overseas plants and account trust relationships between headquarters and plants.
- **Customer design data:** Keep customer drawings and specification documents in a separate repository and monitor exports.

## References

- The Register, Foxconn confirms cyberattack after Nitrogen claims Apple, Nvidia data theft (2026.05.12): https://www.theregister.com/cyber-crime/2026/05/12/foxconn-confirms-cyberattack-after-nitrogen-claims-apple-nvidia-data-theft/5239144
- Industrial Cyber, Ransomware attacks on West Pharmaceutical and Foxconn (2026.05.14): https://industrialcyber.co/manufacturing/ransomware-attacks-on-west-pharmaceutical-and-foxconn-highlight-growing-cyber-risks-to-manufacturing-sector/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
