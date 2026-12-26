# [Incident Record] Chain Attacks on US State Unemployment Benefit and Payment Systems (USA)

> Summary: Unemployment benefit systems in about 10 states halted; SSA connections cut. Attack suspected of using AI tools; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-US-STATES-UI-SYSTEMS |
| Target | Chain Attacks on US State Unemployment Benefit and Payment Systems (USA) |
| Category | Overseas |
| Occurred | 12.4~ |
| Disclosed | 12.14 |
| Type | Service outage |
| Damage | Unemployment benefit systems in about 10 states halted; SSA connections cut |
| Cause | Attack suspected of using AI tools; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- From December 4, systems of about 10 US state governments were attacked, and unemployment benefit systems in Kansas, Maryland, Missouri and Texas stopped [Reported].
- The Social Security Administration (SSA) cut its connections with state unemployment insurance systems as a precaution, and Maryland declared a state of emergency [Official].
- Follow-up (12.23): Kansas declared a disaster emergency on December 21 and confirmed that personal data of people who filed unemployment claims from 2018.7 to 2026.12.9 was taken. It is the third state to declare an emergency, after Maryland and Missouri [Reported].

## 2. Attack Techniques

- Systems of several state governments have been attacked since December 4, and payment operations and health insurance exchanges in some states were also affected. [Reported] ([SecurityWeek, Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks (2026.12)](https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/))
- The SSA said it temporarily cut connections with state unemployment insurance systems 'so that the incident does not spread beyond where it occurred.' [Official] ([SecurityWeek, Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks (2026.12)](https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/))
- Experts believe the attackers used AI tools to increase speed and scope. [Inferred] ([SecurityWeek, Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks (2026.12)](https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/))
- The intrusion method and vulnerability type are undisclosed. The article also linked an article on NemesIIS exploitation but did not explain any connection. Where we looked: SecurityWeek (AP). [Reported] ([SecurityWeek, Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks (2026.12)](https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the patch status and web shell traces of externally exposed state government web services.
- **Inter-agency integration:** Prepare fallback procedures so that core work (verifying new claims) continues even when federal–state system links are cut.

## References

- SecurityWeek, Social Security Administration Cuts Off Some Computer Connections From States Amid Cyberattacks (2026.12.14): https://www.securityweek.com/social-security-administration-cuts-off-some-computer-connections-from-states-amid-cyberattacks/
- The Record, City of Omaha confirms ransomware attack as states declare cyber emergencies (2026.12.23): https://therecord.media/omaha-cyberattack-ransomware-nebraska

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
