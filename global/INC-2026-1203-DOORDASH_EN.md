# [Incident Record] DoorDash (delivery platform, US)

> Summary: Names, emails, phone numbers and delivery addresses, plus some courier information. System vulnerability exploited with AI automation tools.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1203-DOORDASH |
| Target | DoorDash (delivery platform, US) |
| Category | Overseas |
| Occurred | 10.22–11.25 probing |
| Disclosed | 12.3 |
| Type | Data leak |
| Damage | Names, emails, phone numbers and delivery addresses, plus some courier information |
| Cause | System vulnerability exploited with AI automation tools |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US delivery platform DoorDash announced that user data was leaked in an attack using AI automation tools [Official].
- The company did not disclose the number of affected people, but it was reported that HIBP received 274 million unique emails and confirmed the data as genuine [Reported].

## 2. Attack Techniques

- The company said in its incident FAQ that the attacker used automated AI tools to exploit a vulnerability and access company systems. The vulnerability type is undisclosed. [Official] ([BleepingComputer, DoorDash discloses data breach caused by AI-powered cyberattack (2026.12)](https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/))
- There was vulnerability probing from October 22 to November 25; the initial access time and dwell time were not disclosed. [Official] ([BleepingComputer, DoorDash discloses data breach caused by AI-powered cyberattack (2026.12)](https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/))
- The exposed information is mostly names, emails, phone numbers and delivery addresses; for some couriers (Dashers), delivery counts, first delivery date and referral bonus amounts were also exposed. Passwords and full card and bank account numbers were not included. [Official] ([BleepingComputer, DoorDash discloses data breach caused by AI-powered cyberattack (2026.12)](https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/))
- On December 4, The Cabal claimed responsibility and posted a sample of 6.9 million rows, and it was reported that HIBP confirmed 274 million unique emails. [Reported] ([Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12)](https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026))

## 3. Prevention Checkpoints

- **AI automated probing:** Filter bulk probing traffic against externally exposed services with rate limits and a WAF, and turn probing patterns into detection rules. (based on inferred path)
- **Vulnerability management:** Continuously scan externally exposed assets to find and fix vulnerabilities before attackers do. (based on inferred path)
- **Bulk exfiltration of contact details:** Detect bulk queries and exports from the customer and courier contact DB.

## References

- BleepingComputer, DoorDash discloses data breach caused by AI-powered cyberattack (2026.12.3): https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/
- Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12.11): https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
