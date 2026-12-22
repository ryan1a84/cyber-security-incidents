# [Incident Record] Cloud Imperium Games (Star Citizen, UK)

> Summary: Backup systems of the Star Citizen developer breached; names, dates of birth and contact details leaked. Quietly announced six weeks later.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0303-CLOUD-IMPERIUM |
| Target | Cloud Imperium Games (Star Citizen, UK) |
| Category | Overseas Game Company |
| Occurred | 1.21 |
| Disclosed | 3.3 |
| Type | Data leak |
| Damage | Read access to some backup systems, basic account information leaked |
| Cause | Unauthorized access, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Cloud Imperium Games (CIG), developer of 'Star Citizen', announced that some backup systems were accessed read-only in an attack on January 21 [Official].
- The notice appeared only as a login pop-up, not on the RSI site front page or by email, so it became widely known only after reporting on March 3 [Reported].
- The number of affected people was not disclosed. The disclosure date is based on the first report; we could not confirm the notice's posting date [Inferred].

## 2. Attack Techniques

- The company only called it a "systematic and sophisticated attack" and said the access was read-only. [Official] ([PC Gamer, Star Citizen studio suffered a data breach in January and some players aren't happy with the very quiet disclosure (2026.3)](https://pcgamer.com/games/sim/star-citizen-studio-suffered-a-data-breach-in-january-and-some-players-arent-happy-with-the-very-quiet-disclosure-that-only-happened-this-week))
- Leaked items were names, usernames, dates of birth, contact details and account metadata; it said payment information and passwords were not affected. [Official] ([PC Gamer, Star Citizen studio suffered a data breach in January and some players aren't happy with the very quiet disclosure (2026.3)](https://pcgamer.com/games/sim/star-citizen-studio-suffered-a-data-breach-in-january-and-some-players-arent-happy-with-the-very-quiet-disclosure-that-only-happened-this-week))
- The intrusion method and vulnerability type are undisclosed. Whether an outsourced processor was involved and the duration of the intrusion were also not disclosed. [Reported] ([CyberInsider, Star Citizen players' data compromised in a backup system intrusion (2026.3)](https://cyberinsider.com/star-citizen-players-data-compromised-in-a-backup-system-intrusion/))
- Where we looked: PC Gamer and CyberInsider reports covering the CIG notice. [Reported] ([CyberInsider, Star Citizen players' data compromised in a backup system intrusion (2026.3)](https://cyberinsider.com/star-citizen-players-data-compromised-in-a-backup-system-intrusion/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Separate backup storage access accounts from operational accounts, and keep backup read permissions to a minimum.
- **Notification:** Announce account information leaks by email and notice, not a login pop-up, and disclose sooner.

## References

- PC Gamer, Star Citizen studio suffered a data breach in January and some players aren't happy with the very quiet disclosure (2026.3.3): https://pcgamer.com/games/sim/star-citizen-studio-suffered-a-data-breach-in-january-and-some-players-arent-happy-with-the-very-quiet-disclosure-that-only-happened-this-week
- CyberInsider, Star Citizen players' data compromised in a backup system intrusion (2026.3.3): https://cyberinsider.com/star-citizen-players-data-compromised-in-a-backup-system-intrusion/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
