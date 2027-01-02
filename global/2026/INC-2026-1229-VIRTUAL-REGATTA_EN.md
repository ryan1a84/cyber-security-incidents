# [Incident Record] Virtual Regatta (sailing game, official Vendée Globe game, France)

> Summary: Players' emails, nicknames, hashed passwords, purchases; some old forum messages; scale undisclosed. Several flaws in the Offshore platform exploited; types undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-VIRTUAL-REGATTA |
| Target | Virtual Regatta (sailing game, official Vendée Globe game, France) |
| Category | Overseas game company |
| Occurred | 12.27–12.28 |
| Disclosed | 12.29 |
| Type | Data leak |
| Damage | Players' emails, nicknames, hashed passwords, purchases; some old forum messages; scale undisclosed |
| Cause | Several flaws in the Offshore platform exploited; types undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.27 night–12.28: An outsider got into account data and copied it. [Reported]
- 12.29: Affected players were emailed. Access keys were renewed and the CNIL notified. [Reported]
- The game has over a million players in 190 countries. That is not the number affected. [Reported]

## 2. Attack Techniques

- The attacker used several flaws to reach accounts on the Offshore platform. [Reported] ([Cyberattaque.org, Virtual Regatta confirms a cyberattack (French) (2026.12.29)](https://www.cyberattaque.org/virtual-regatta-le-jeu-officiel-du-vendee-globe-confirme-une-cyberattaque/))
- Temporary passwords made by the service were readable. The company revoked them. [Reported] ([Cyberattaque.org, Virtual Regatta confirms a cyberattack (French) (2026.12.29)](https://www.cyberattaque.org/virtual-regatta-le-jeu-officiel-du-vendee-globe-confirme-une-cyberattaque/))
- Where we looked: Cyberattaque.org.

## 3. Prevention Checkpoints

- **Temporary passwords:** Do not store them in plain text; use one-time links.
- **Old forums:** Remove messages and member data of closed forums from live servers.

## References

- Cyberattaque.org, Virtual Regatta confirms a cyberattack (French) (2026.12.29): https://www.cyberattaque.org/virtual-regatta-le-jeu-officiel-du-vendee-globe-confirme-une-cyberattaque/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
