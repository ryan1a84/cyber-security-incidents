# [Incident Record] Osaka Metropolitan University (Japan)

> Summary: About 500 servers halted and classes canceled due to a suspected ransomware attack. Intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1005-OSAKA-METRO-UNIV |
| Target | Osaka Metropolitan University (Japan) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.5 |
| Type | Ransomware |
| Damage | About 500 servers halted and classes canceled; concern over exposure of data of up to 130,000 people |
| Cause | Suspected ransomware; intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Osaka Metropolitan University announced a system outage at a press conference on October 5 and said ransomware appears to be the cause [Official].
- About 500 servers stopped, and classes were canceled at least through Thursday. Admissions and enrollment systems on external servers and the affiliated hospital's electronic medical records operated normally [Reported].
- There are reports that names, addresses and emails of at least 130,000 current students, alumni, staff and others may have been exposed, but the university has not confirmed a leak [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- It did not disclose the attacking group, whether a ransom was demanded, or the intrusion path, and is investigating with outside experts. [Reported] ([The Record, Osaka Metropolitan University cancels classes after suspected ransomware attack (2026.10.6)](https://therecord.media/osaka-university-cancels-classes-ransomware))
- Where we looked: The Record report (citing the university notice and Japanese media coverage of the press conference).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing patches and account MFA on external touchpoints such as VPN and remote access equipment.
- **Reducing damage:** Segment academic and research servers and keep isolated backups that ransomware cannot reach.

## References

- The Record, Osaka Metropolitan University cancels classes after suspected ransomware attack (2026.10.6): https://therecord.media/osaka-university-cancels-classes-ransomware

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
