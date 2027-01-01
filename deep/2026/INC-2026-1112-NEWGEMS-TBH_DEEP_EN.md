# [Deep Analysis] Newgem Studio (뉴젬스튜디오) TBH: Taskbar Hero (leak via management tool of an external game server service)

> Incident record: [INC-2026-1112-NEWGEMS-TBH](../../Korea/2026/INC-2026-1112-NEWGEMS-TBH_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (all accounts that connected even once before 2026.11.9 15:59 KST; passwords and payment info excluded) |
| Attack Cost | Medium (found a vulnerability in the management tool of an external game server service, not the game company, and downloaded repeatedly for 3 weeks) |
| Evidence Level | Medium: the developer's Steam notice was relayed with the same content by 3 outlets in Korea, Taiwan, and Japan. Vendor name and vulnerability type undisclosed |
| Threat Actor | Unknown. No source has provided attribution evidence |

Evidence tags: [Official] statements by the affected organization or authorities, [Reported] facts observed in media reports and security vendor reports, [Claimed] claims by attackers or third parties (unverified), [Inferred] judgments of a source or of this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- The cause is a vulnerability in the "management tool" of an external game server service used by the game [Official] (Gamemeca (게임메카), 4Gamers).
- A third party downloaded user data during 10.17~11.8 [Official] (Gamemeca, 4Gamers, Gaming ST (게이밍ST)).
- The game company did not detect it itself and learned of it on 11.9 from the vendor's notice [Official] (Gamemeca).
- Leaked items include SteamID64, last access IP, motherboard model or computer name, OS, and account sanction/withdrawal status [Official] (Gamemeca, Gaming ST).
- Passwords and payment info were excluded [Official] (Gamemeca, Gaming ST).

**Unconfirmed**
- Neither the notice nor reports named the external game server service (BaaS) [Reported] (Gamemeca, 4Gamers, Gaming ST).
- The type of management tool vulnerability (authentication bypass, permission flaw, exposed key, etc.) was not disclosed.
- Whether other games using the same vendor were affected was not disclosed.
- The exact number of affected accounts was not disclosed. Peak concurrent users after launch was about 546,000 [Reported] (Gamemeca).
- There is no evidence linking it to the incident at Korean BaaS provider Backend (뒤끝). The article on Backend's 11.26~28 incident (Dailysecu (데일리시큐)) does not mention this game or developer [Reported].

**This document's assessment**
- The problem is a structure in which the entire player table could be downloaded from the vendor console rather than from the game company's servers [Inferred].
- Device information and sanction status appear to be data used for detecting abuse and ban evasion [Inferred]. It should be seen not only as a personal data leak but also as a leak of anti-cheat operational information [Inferred].
- Neither the game company nor the vendor caught 3 weeks of repeated downloads in real time [Inferred] (judged from the notification date).

## 2. Timeline

- **2026.5:** Released for free on Steam [Reported] (Gamemeca)
- **10.17~11.8:** Third party downloads user data via the management tool vulnerability [Official] (Gamemeca, 4Gamers, Gaming ST)
- **11.9:** Vendor notifies developer, developer confirms [Official] (Gamemeca). Cut-off time for affected accounts is 11.9 15:59 KST [Official] (Gamemeca, Gaming ST)
- **11.12:** Developer discloses via Steam notice [Official] (Gamemeca, 4Gamers)
- **Afterwards:** Vendor reports to PIPC and KISA and cooperates with the investigation [Official] (Gamemeca, 4Gamers)

How the vendor learned of the breach (in-house detection, external tip) was not disclosed.

## 3. Attack Techniques

| Stage | Description | ATT&CK | Evidence |
|---|---|---|---|
| Initial access | Exploitation of a vulnerability in the external game server service's management tool | T1199 (game company view), T1190 (vendor view) | [Official] Gamemeca, 4Gamers |
| Collection | Download of player account data via the management tool | T1213 | [Official] Gamemeca, Gaming ST |
| Exfiltration | Downloads over about 3 weeks, 10.17~11.8 | Unknown | [Official] Gamemeca |

- No source specified ATT&CK techniques. All mappings in the table are this document's.
- The incident record uses an inferred mapping of T1199. From the vendor's side it is closer to an attack on an externally exposed management tool (T1190) [Inferred].
- Judging from the follow-up measures, management permission settings may have been related to the cause [Inferred].
  - Vendor: re-examined and strengthened server management permissions and security settings [Official] (Gaming ST, 4Gamers)
  - Developer: reviewed server data access permissions and strengthened security of all developer accounts with game server access [Official] (4Gamers, Gamemeca)

## 4. Threat Actor

- No source has named or attributed the attacker.
- As of the notice, no cases of misuse of the leaked data had been received [Official] (Gamemeca, Gaming ST).

## 5. Impact

- Scope: accounts that connected even once before 11.9 15:59 KST [Official] (Gamemeca, Gaming ST). 4Gamers wrote 14:59 Taiwan time (the same moment) [Reported].
- Leaked items [Official] (Gamemeca, Gaming ST, 4Gamers):
  - SteamID64
  - Game server account UUID, sign-up time
  - Last access time, last access IP
  - Motherboard model or computer name
  - OS type and version
  - Account sanction/withdrawal status (4Gamers did not list this item)
- Items not leaked: passwords, payment info [Official] (Gamemeca, Gaming ST).
- The developer said the leaked data alone cannot be used to log in to or pay on Steam, or to access or change other players' data [Official] (Gamemeca, 4Gamers).
- The developer warned of possible phishing impersonating the operators. It announced, "We will not contact you first via Steam friend requests, chats, or trade offers" [Official] (Gamemeca, 4Gamers).

## 6. Detection and Prevention Recommendations

**Development**
- Reduce device information at the collection stage. Store computer names as server-side salted hashes instead of the original.
- Keep account status (sanction reason, level) separate from the basic player table, under separate permissions.
- Check whether the game company can itself restrict the fields that can be exported from the vendor console.

**Operations**
- Apply MFA and IP restrictions to BaaS console and management tool accounts (report Chapter 7, item 3).
- Require the vendor to provide management tool access logs and alarms on bulk lookups/downloads. 3 weeks of repeated downloads is a pattern that volume-based alarms can catch.
- Regularly delete unused developer and sub-administrator accounts.
- After the incident notice, run a separate reporting channel for Steam impersonation phishing.

**Management**
- Include breach notification deadlines, log provision, and joint incident investigation clauses in BaaS contracts.
- Set criteria for naming the vendor in notices. Other game companies using the same vendor need to be able to check.
- Small developers often entrust servers to BaaS. Include the vendor's security level (authentication, audit logs, permission separation) in adoption evaluation criteria.

## 7. Game Security Perspective (Accounts, Virtual Currency, Client, Cheats)

**Cheats/abuse: what it means that device identifiers and sanction status leaked together**
- Motherboard model, computer name, and OS have the character of a device fingerprint used to detect multi-accounting and ban evasion [Inferred].
- With sanction status and device information in the same row, an attacker can reverse-engineer which device characteristics were tied to sanctions [Inferred]. This is useful data for makers of ban evasion tools [Inferred].
- Response: change the source values used in hardware ID (HWID) logic or adjust their weights. Assume that blocking rules relying only on the leaked fingerprints can be bypassed [Inferred].
- For idle games, macro and auto-farming abuse is the core threat. If the list of sanctioned accounts becomes known externally, gold farm operators could use it to infer detection criteria [Inferred].

**Accounts: Steam account takeover and cash-out flow**
- SteamID64 and access IP alone do not allow login [Official] (Gamemeca). The risk is targeted phishing.
- The developer specifically warned about trade offers and friend requests [Official] (4Gamers, Gaming ST). This appears to reflect concern about impersonation scams targeting Steam inventory items [Inferred].
- Typical flow: message impersonating the operator or Steam Support → fake Steam login page → theft of session/Steam Guard code → inventory items traded to the attacker's account → cashed out on the market or external exchanges [Inferred].
- Gaming ST advised suspicion of Discord-based "Steam Support" impersonation and "ban warning" messages [Reported].
- Computer names commonly include real names. Combined with IPs, they become material that raises the credibility of targeted phishing [Inferred].

**Virtual currency**
- The developer said accessing or changing other players' game data is not possible [Official] (Gamemeca).
- However, if the management tool allowed "download," the vendor should be asked whether "modify" was also possible [Inferred]. It is safer to reconcile currency/item grant logs for the incident period against the ledger.
- Report Chapter 7 noted that if a BaaS console account is compromised, even currency issuance permissions are at risk [Inferred] (report Chapter 7, based on the Backend case).

**Client**
- This is not an incident caused by client tampering. It is a flaw on the server operations tool side [Inferred].
- The device information the client collects and sends to the server became the scope of the leak. Redefine client telemetry collection items as "the minimum strictly necessary for detection" [Inferred].

## 8. Sources

- Gamemeca, Steam idle game Taskbar Hero personal data leak (2026.11.13): https://www.gamemeca.com/en/view.php?gid=1783483
- 4Gamers, Task Bar Hero player data leak (2026.11.12): https://www.4gamers.com.tw/news/detail/83268/task-bar-hero-player-data-breach
- Gaming ST, Taskbar Hero information leak (2026.11): https://gaming-st.com/pc-games/taskbar-hero-data-breach-scam-guide/
- Dailysecu, Backend console account leak (2026.12.3): https://www.dailysecu.com/news/articleView.html?idxno=209921 (for checking any link)
- Report: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, Chapter 7
