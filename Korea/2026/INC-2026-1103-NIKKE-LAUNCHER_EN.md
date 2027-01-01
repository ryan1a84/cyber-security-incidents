# [Incident Record] GODDESS OF VICTORY: NIKKE PC launcher

> Summary: Remote-control malware on some PCs. CDN JS tampered with, no integrity verification (3.6).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1103-NIKKE-LAUNCHER |
| Target | GODDESS OF VICTORY: NIKKE (승리의 여신: 니케) PC launcher |
| Category | Domestic Game |
| Occurred | 9.27 |
| Disclosed | 11.3 |
| Type | - |
| Damage | Remote-control malware on some PCs |
| Cause | CDN JS tampered with, no integrity verification (3.6) |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported. Company acknowledged] |
| Record Date | 2026-12-30 |

## 1. Incident Overview (Report 3.6 NIKKE PC launcher (game distribution path supply chain))

- **Timeline:**
  - September 27: Four launcher JS files on publisher Level Infinite's CDN were tampered with all at once within about one minute [Reported].
  - November 3: Exposed by an external tip from the user community.
  - November 5: Level Infinite acknowledged the tampering and apologized, and announced integrity verification of externally loaded files and minimized launcher privileges as prevention measures [Official].
  The scale of damage was not disclosed.
- **Infection flow [Reported, researcher report/BleepingComputer]:**
  1. The launcher connects a JS bridge to an embedded browser and loads web resources from the CDN every time it runs.
  2. The tampered JS loads an external loader script from an obfuscated address.
  3. The loader uses the launcher's native file download function to fetch a second-stage file, saves and runs it in the log folder, then deletes it.
  4. The final payload is LuaJIT bytecode remote-control malware (K2F), which runs in the launcher's embedded Lua runtime without creating a separate executable on disk. C2 communication also goes through the launcher browser.
- **Malicious capabilities [Reported]:**
  - Remote command execution, screen capture
  - Theft targets: NIKKE accounts, browser-saved passwords and cookies (bypassing app-bound encryption), credentials for SSH, cloud, GitHub, etc., 28 wallet extensions
  - Persistence: COM hijacking
  - Privileges: The launcher ran with administrator privileges, so the malware obtained administrator privileges as well.
- **Open questions:**
  - The company explained that an external script domain had been taken over by a third party [Official].
  - The researcher says the domain was re-registered after expiring and the original scripts had no reference to it, and believes CDN write access was separately compromised [Reported].
  - How CDN write access was obtained has not been confirmed.
- **Why it wasn't stopped [Inferred]:**
  - Remote JS had no signature/SRI verification.
  - Web pages could call file download and execution functions (JS bridge).
  - The launcher ran with administrator privileges.
  - There was no monitoring for tampering with original CDN files.
- Resources that a game client or launcher fetches and runs remotely become an attack path as-is without signature/hash verification.

### Downstream/chain impact and follow-up notices

- 11.5: Level Infinite formally apologized, saying some game service domains were hijacked on 9.27, four CDN scripts downloaded by the launcher were tampered with, and malware reached user PCs from 10.30. It completed a security patch by noon on 11.4 and added automatic scan-and-removal to the PC client on 11.5. [Reported]
- 12.27: Level Infinite admitted that one domain used by the launcher was outside its control and apologized. A researcher had warned on 12.26. The company said it found no tampering or malware. [Reported]

## 2. Attack Techniques

- The tampered JS loader used insightjs[.]com as its primary domain and insightjs[.]org as a backup. [Reported] ([BleepingComputer, NIKKE launcher hacked (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- The second-stage LuaJIT payload was named insight.bundle. [Reported] ([BleepingComputer, NIKKE launcher hacked (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- There was a command to install a malicious DLL (platform_experience_helper.dll) that persists after the launcher is closed. [Reported] ([BleepingComputer, NIKKE launcher hacked (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- The k2f_chan string in debug.log in the install folder is a trace of the Lua agent running. [Reported] ([BleepingComputer, NIKKE launcher hacked (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- The malware was confirmed to have actually run on some PCs from October 24. [Reported] ([MTN, Shift Up NIKKE hacking suspicions spread (2026.11.4)](https://news.mtn.co.kr/article/2026110410574629035))
- It came to light through a GitHub report by independent researcher MotherSphere, and a fixed version was released at 02:30 on November 4. [Reported] ([BleepingComputer, NIKKE launcher hacked (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- Deep analysis: [deep/INC-2026-1103-NIKKE-LAUNCHER_DEEP_EN.md](../../deep/2026/INC-2026-1103-NIKKE-LAUNCHER_DEEP_EN.md)

## 3. Prevention Checkpoints

- **Launcher remote JS:** JS fetched from the CDN must pass signature/hash verification before it runs.
- **Original CDN files:** Monitor hash changes to launcher JS to catch tampering before an external tip.
- **Launcher privileges:** Change the launcher to run without administrator privileges.
- Recommendations by Development/Operations/Management: [Deep analysis Chapter 6](../../deep/2026/INC-2026-1103-NIKKE-LAUNCHER_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- MTN, NIKKE hacking suspicions (2026.11.4): https://news.mtn.co.kr/article/2026110410574629035
- BleepingComputer, NIKKE launcher hacked (2026.11.4): https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/
- Gamemeca (게임메카), Nikke PC launcher hacking official apology, please conduct inspections and security measures (2026.11.5): https://www.gamemeca.com/en/view.php?gid=1782993
- Jikenjiko, NIKKE launcher domain outside company control (2026.12.27): https://www.jikenjiko-hukabori.com/article/post-543755.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
