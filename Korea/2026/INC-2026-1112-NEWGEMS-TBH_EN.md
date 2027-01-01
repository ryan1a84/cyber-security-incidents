# [Incident Record] Newgems Studio (뉴젬스튜디오) (TBH: Task Bar Hero (태스크바 히어로))

> Summary: SteamID64, access IPs and device information, all accounts. User data downloaded via a vulnerability in an external game server service's management tool.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-NEWGEMS-TBH |
| Target | Newgems Studio (TBH: Task Bar Hero) |
| Category | Domestic Game |
| Occurred | 10.17–11.8 |
| Disclosed | 11.12 |
| Type | - |
| Damage | SteamID64, access IPs and device information, all accounts |
| Cause | User data downloaded via a vulnerability in an external game server service's management tool |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- User data downloaded via a vulnerability in an external game server service's management tool
- 10.17–11.8 a third party downloaded user data, 11.9 notified by the provider [Official]
- Game server account UUIDs, sign-up and access times, device information; passwords and payment information excluded [Official]
- Vulnerability patched and access blocked; the provider reported to PIPC and KISA [Official]
- Not confirmed: the name of the external game server service (BaaS) is undisclosed in both notices and reports. It overlaps with the timing of the Backend (뒤끝) incident (11.8), but there is no evidence of a link [Inferred].

## 2. Attack Techniques

- After the incident, the provider checked and strengthened server admin privileges and security settings. [Official] ([Gaming ST (게이밍ST), Task Bar Hero information leak (タスクバーヒーローの情報漏えい) (2026.11)](https://gaming-st.com/pc-games/taskbar-hero-data-breach-scam-guide/))
- The developer strengthened security on all developer accounts with access to the game server. [Official] ([4Gamers, Task Bar Hero player data leak (玩家資料外洩) (2026.11.12)](https://www.4gamers.com.tw/news/detail/83268/task-bar-hero-player-data-breach))
- Exposed items also included motherboard model, computer name and account status (sanctioned/deleted). [Official] ([Gaming ST, Task Bar Hero information leak (2026.11)](https://gaming-st.com/pc-games/taskbar-hero-data-breach-scam-guide/))
- The developer warned that the data could be used for scams impersonating operators and urged caution with Steam friend requests and trade offers. [Official] ([4Gamers, Task Bar Hero player data leak (2026.11.12)](https://www.4gamers.com.tw/news/detail/83268/task-bar-hero-player-data-breach))
- Deep analysis: [deep/INC-2026-1112-NEWGEMS-TBH_DEEP_EN.md](../../deep/2026/INC-2026-1112-NEWGEMS-TBH_DEEP_EN.md)

## 3. Prevention Checkpoints

- **BaaS management tool:** Verify the provider's management tool access controls and patch history at contract time.
- **User data exfiltration:** Receive alerts on bulk downloads of user data from the BaaS.
- Recommendations by Development/Operations/Management: [Deep analysis Chapter 6](../../deep/2026/INC-2026-1112-NEWGEMS-TBH_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- GameMeca (게임메카), Personal data leak in Steam idle game Task Bar Hero (2026.11.13): https://www.gamemeca.com/en/view.php?gid=1783483
- Gaming ST, Task Bar Hero information leak (タスクバーヒーローの情報漏えい) (2026.11): https://gaming-st.com/pc-games/taskbar-hero-data-breach-scam-guide/
- 4Gamers, Task Bar Hero player data leak (玩家資料外洩) (2026.11.12): https://www.4gamers.com.tw/news/detail/83268/task-bar-hero-player-data-breach

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8 and 4.5
