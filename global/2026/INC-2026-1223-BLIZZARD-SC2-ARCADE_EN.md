# [Incident Record] Blizzard (StarCraft II Arcade, US)

> Summary: Malicious files saved to players' PCs just by opening the Arcade list; no evidence they ran. Maps published with malicious files in place of icons.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-BLIZZARD-SC2-ARCADE |
| Target | Blizzard (StarCraft II Arcade, US) |
| Category | Overseas Game Company |
| Occurred | 12.21 |
| Disclosed | 12.23 |
| Type | Malicious file distribution |
| Damage | Malicious files saved to players' PCs just by opening the Arcade list; no evidence they ran |
| Cause | Maps published with malicious files in place of icons |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Distribution integrity (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.21–12.22: Seven maps with malicious files went up on the US, European and Korean servers. Antivirus flagged Bladabindi and WannaCrypt in the Battle.net cache folder. [Reported]
- 12.23 (12.24 KST): Blizzard disabled map publishing, banned the accounts and deleted the maps. It found no evidence that the files ran. [Official]
- SOOP postponed round 8 of GSL CK. Map publishing was still off on 12.30. [Reported]

## 2. Attack Techniques

- The game downloads an icon as soon as a map appears in a list. It checked neither file type nor size, and one icon was 286 MB. [Reported] ([AI Game Dev, StarCraft II Arcade Malware (2026.12)](https://ai-game.dev/blog/starcraft-2-arcade-malware-map-images))
- It only compared the file with the published hash. A malicious upload passes that check. [Reported] ([AI Game Dev, StarCraft II Arcade Malware (2026.12)](https://ai-game.dev/blog/starcraft-2-arcade-malware-map-images))
- Six accounts uploaded 15 files: 13 held a WannaCry launcher and one a remote access trojan. [Reported] ([AI Game Dev, StarCraft II Arcade Malware (2026.12)](https://ai-game.dev/blog/starcraft-2-arcade-malware-map-images))
- Where we looked: Blizzard forum, Inven Global, GameY, AI Game Dev, pwn.watch. The original report by community researcher Talv did not open.

## 3. Prevention Checkpoints

- **UGC uploads:** Decode and re-encode images on the server and distribute only the result. Limit type and size.
- **Client:** Check magic bytes of downloads and do not save files that do not match.
- **Players:** Let antivirus delete flagged cache files, and do not open them.

## References

- Blizzard, Map Publishing Disabled (2026.12.24 UTC): https://us.forums.blizzard.com/en/sc2/t/map-publishing-disabled/33305
- Inven Global, Arcade map publishing stays disabled (2026.12.30): https://www.invenglobal.com/articles/30663/starcraft-ii-arcade-map-publishing-stays-disabled-a-week-after-malware-scare
- GameY, SC2 map publishing halted again (2026.12.25): https://www.gamey.kr/news/articleView.html?idxno=3020549
- AI Game Dev, StarCraft II Arcade Malware (2026.12): https://ai-game.dev/blog/starcraft-2-arcade-malware-map-images
- pwn.watch, StarCraft II Arcade malware (2026.12.29): https://pwn.watch/i/starcraft-2-arcade-malware-map-publishing-disabled-dec-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
