# [Incident Record] Commonwealth of Virginia (four state agencies, USA)

> Summary: Eight systems at four agencies and one vendor hit, no data loss. Opportunistic attempts on public-facing sites, details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-VIRGINIA-STATE-AGENCIES |
| Target | Commonwealth of Virginia (four state agencies, USA) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.15 |
| Type | Unauthorized access |
| Damage | Eight systems at four agencies and one vendor hit, no data loss |
| Cause | Opportunistic attempts on public-facing sites, details undisclosed |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- At a December 15 news conference, Virginia said it faced two rounds of attacks over 48 hours the previous week, hitting eight systems at four agencies and one outside vendor. It did not name them. [Reported]
- Affected systems were quarantined and handled, and officials said no personal information was compromised. A separate attack on the unemployment system was blocked. [Reported]
- The state announced a 24/7 cyber response center costing about $500,000, set up with help from the National Guard. [Reported]

## 2. Attack Techniques

- The state CIO said attackers did not pick specific systems but compromised whatever they could find. The flaw used was not disclosed. [Reported] ([WTVR(CBS 6), Cyberattack Update: Virginia to build cyber response center (2026.12)](https://www.wtvr.com/news/local-news/cyberattack-response-center-dec-15-2026))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([WTVR(CBS 6), Cyberattack Update: Virginia to build cyber response center (2026.12)](https://www.wtvr.com/news/local-news/cyberattack-response-center-dec-15-2026))
- Where we looked: WTVR(CBS 6).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Inventory public websites and shut unused ones to give opportunistic attackers fewer targets.
- **Isolate and rebuild fast:** Prepare to rebuild a compromised server from a clean image within hours instead of repairing it.

## References

- WTVR(CBS 6), Cyberattack Update: Virginia to build cyber response center (2026.12.15): https://www.wtvr.com/news/local-news/cyberattack-response-center-dec-15-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
