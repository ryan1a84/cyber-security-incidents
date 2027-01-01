# [Deep Analysis] GODDESS OF VICTORY: NIKKE (승리의 여신: 니케) PC Launcher Tampering (CDN JS → LuaJIT Remote Control)

> Incident record: [INC-2026-1103-NIKKE-LAUNCHER](../../Korea/2026/INC-2026-1103-NIKKE-LAUNCHER_EN.md) · As of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (all Windows users who ran the PC launcher even once after 9.27 15:41 are in scope. Actual number of infections undisclosed) |
| Attack Cost | Medium (acquiring external domains + obtaining write access to the publisher's CDN files + preparing multi-stage loader and RAT) |
| Evidence Level | Medium: the publisher officially acknowledged the tampering and its timing. Infection details are based on the researcher's GitHub report and BleepingComputer; the researcher's original could not be opened directly for this document |
| Threat Actor | Unknown. No source has offered attribution evidence |

Evidence tags: [Official] announcements by the affected organization or authorities, [Reported] facts observed in media reports and security vendor reports, [Claimed] claims by attackers or third parties (unverified), [Inferred] judgments by a source or by this document. Impact scale and evidence level are stated separately.

## 1. Key Findings

**Confirmed**
- Four launcher scripts on publisher Level Infinite (레벨 인피니트)'s official CDN were tampered with at 15:41–15:42 on 9.27 [Official] (Digital Daily (디지털데일리)).
- At 10:59 the same day, an external domain used by some game services passed to a third party [Official] (Digital Daily).
- Level Infinite apologized, saying "an official program could instead have threatened users' safety" [Official] (Digital Daily).
- The tampered scripts fetched a remote loader and installed a remote control agent (K2F) via a LuaJIT payload [Reported] (BleepingComputer).
- There was a command to install a malicious DLL that persists even after the launcher is closed [Reported] (BleepingComputer).

**Unconfirmed**
- How the attacker obtained write access to the CDN files has not been disclosed [Reported] (report Sections 3.6 and 9).
- The actual number of infected PCs and the scale of domestic damage have not been disclosed [Reported] (MTN, BleepingComputer).
- The following items appear in report Section 3.6 but not in the BleepingComputer article. They could not be rechecked because the researcher's original could not be opened.
  - COM hijacking persistence, launcher running with administrator privileges
  - Bypass of browser app-bound encryption, 28 wallet extensions
  - Re-registration after domain expiry, no reference in the original script
- The date the malware actually began executing differs by source. MTN said 10.24; Level Infinite said distribution began at 03:52 on 10.30 [Reported/Official].

**This document's judgment**
- The CDN files changed about 4 hours 40 minutes after the domain was acquired (10:59) [Official] (Digital Daily). The sequence implies that taking the domain alone was not enough and that separate write access to the CDN origin was needed [Inferred].
- The company's explanation ("external domain takeover") alone does not explain the CDN tampering. A separate compromise of the CDN deployment account or pipeline is likely [Inferred].
- The essence is "a launcher design that opened a native download-and-execute bridge to unsigned remote JS" [Inferred].

## 2. Timeline

- **9.27 10:59:** An external domain for some game services passed to a third party [Official] (Digital Daily)
- **9.27 15:41–15:42:** Four launcher scripts on the official CDN tampered with [Official] (Digital Daily)
- **10.24:** Malware actually began executing on some PCs [Reported] (MTN)
- **10.30 03:52:** Malware distribution via the tampered scripts began [Official] (Digital Daily)
- **11.3:** Made public through researcher MotherSphere's GitHub analysis, 37 days after it began [Reported] (BleepingComputer, MTN)
- **11.3 22:26 GMT:** Three had been switched to clean versions, but one was still serving the tampered version [Reported] (BleepingComputer)
- **11.4 around 00:00:** The company became aware of abnormal behavior and began responding [Official] (Digital Daily)
- **11.4 02:04–02:23:** Three anomalous scripts replaced [Official] (Digital Daily)
- **11.4 around 02:30:** Client update released [Reported] (BleepingComputer)
- **11.4 12:09:** CDN cache refresh for the remaining file completed [Official] (Digital Daily)
- **11.5:** Official apology. From 08:00, automatic malware detection and removal added to the PC client [Official] (Digital Daily)

## 3. Attack Techniques

| Stage | Description | ATT&CK | Evidence |
|---|---|---|---|
| Resource development | Acquired external domains (2: primary and backup, names resembling legitimate services) | T1583.001 | [Official] Digital Daily, [Reported] BleepingComputer |
| Initial access | Tampered with 4 launcher JS files on the publisher CDN | T1195.002 | [Official] Digital Daily |
| Execution | On launcher start, tampered JS runs an obfuscated loader; falls back to the backup domain on failure | T1059.007, T1008 | [Reported] BleepingComputer |
| Execution | Downloads and runs a second-stage LuaJIT bundle via the launcher's native functions | T1105, T1059 | [Reported] BleepingComputer |
| Defense evasion | Saves second-stage files to the log folder, runs them, then deletes them | T1070.004 | [Reported] report Section 3.6 (researcher report) |
| Persistence | Installs a malicious DLL that persists after the launcher exits | T1546.015 | [Reported] BleepingComputer (DLL), report Section 3.6 (COM hijacking) |
| Collection | Remote commands, file viewing and download, screen capture | T1113, T1005 | [Reported] BleepingComputer |
| Credentials | NIKKE accounts, browser-stored information | T1555.003, T1539 | [Reported] BleepingComputer |
| Credentials | Strings targeting recovery phrases and private keys of browser wallet extensions | T1005 | [Reported] BleepingComputer |
| C2 | Communication routed through the launcher's embedded browser | T1071.001 | [Reported] report Section 3.6 (researcher report) |

- No source specified ATT&CK techniques. All mappings in the table are this document's.
- The incident record inferred-mapped initial access to T1199 (Trusted Relationship). From the user's perspective, the official distribution channel was contaminated, so T1195.002 fits better [Inferred].
- Raw IOCs such as domains, file names and log strings are not included. They are in the BleepingComputer original.
- BleepingComputer wrote that a specific string in the install-folder logs only shows "Lua agent execution" and does not confirm DLL loading [Reported].
- The backup domain currently displays a warning in 4 languages to "close the launcher," but it is not a publisher notice and its operator is unclear [Reported] (BleepingComputer).

## 4. Threat Actor

- No source has named or attributed the attacker.
- Level Infinite said only "a third party" [Official] (BleepingComputer, Digital Daily).
- Given that it targeted wallet extensions and even SSH, cloud and GitHub credentials, it appears to be financially motivated information theft [Inferred] (judged from the theft targets in report Section 3.6).

## 5. Impact

- Scope: Windows users who ran the PC launcher at least once after 9.27 15:41 [Official] (Digital Daily). Users who used only mobile are not affected [Official].
- The number of infections has not been disclosed [Reported] (MTN, BleepingComputer). The "45 million downloads" cited by BleepingComputer are cumulative downloads, not the scale of damage [Reported].
- The company said users' PC and account information may have been exposed [Official] (Digital Daily).
- Company guidance [Official] (Digital Daily):
  - Change passwords on a device that is not infected
  - Revoke and reissue API keys and access tokens stored on the PC
  - Report external account anomalies and financial damage to customer service; in-game compensation being prepared
- Level Infinite is a Tencent subsidiary that also services PUBG Mobile global, Delta Force and Arena Breakout [Reported] (MTN). No similar breach has been confirmed in other titles [Reported] (MTN, as of GameLoop).
- Company prevention measures: an integrity verification system for externally loaded files, least privilege per launcher function, strengthened security monitoring [Official] (Digital Daily).

## 6. Detection and Prevention Recommendations

**Development**
- Put launcher UI resources inside the signed installation package. If they must be fetched remotely, sign the manifest, pin the public key in the launcher binary and verify before loading.
- Apply a strict CSP (`script-src` allowlist) to the embedded browser. Tampered JS is then blocked at the stage of loading a loader from an external domain.
- Have the JS bridge check the caller's origin. Do not expose a "download arbitrary URL → execute arbitrary path" function.
- Check the publisher signature of downloaded files before execution. Include Lua scripts and bytecode in signature verification.
- Run the launcher UI with normal user privileges, and separate only installation and patching into a dedicated service with narrow IPC.

**Operations**
- Compare object change events at the CDN origin against the release manifest hashes. This incident's pattern of 4 files changing within one minute outside a release window should trigger an immediate alarm.
- Give CDN write credentials only to the CI pipeline and block direct uploads from human accounts.
- Use launcher telemetry to collect communication outside the allowed domain list, child process creation by the launcher, and DLL writes to abnormal paths.
- Record the expiry dates and ownership of external domains referenced by the service in the asset register.

**Management**
- Put deadlines for notifying distribution-channel breaches and log-sharing obligations into the contract between the developer (Shift Up (시프트업)) and the publisher (Level Infinite).
- For 37 days, no one knew until an external researcher reported it. Designate who is responsible for monitoring the launcher and CDN.
- Explicitly include launcher, patcher and CDN resources in bug bounty scope.

## 7. Game Security Perspective (Accounts, Virtual Currency, Client, Cheats)

**Launcher and patcher signature verification**
- Even if the launcher executable was signed, the JS fetched remotely every time was outside the scope of signing [Inferred]. The core gap is that the unit of signature verification stopped at the "binary."
- Patchers usually verify integrity with a file hash manifest. The same standard must apply to UI web resources.
- SRI alone is not enough. SRI does not cover dynamically loaded second-stage scripts and native downloads [Inferred].

**Malware inside a trusted process**
- The payload ran in the launcher's embedded Lua runtime and created no separate executable [Reported] (report Section 3.6). In effect it ran inside a process that EDR and anti-cheat trust via allowlists [Inferred].
- Anti-cheat usually looks for "an external process attaching to the game." Code execution inside a publisher-signed launcher is outside its detection model [Inferred].
- The remedy is to treat the launcher itself as a protected asset. Restrict the launcher's Lua `load` and bytecode loading paths to signed scripts only.
- LuaJIT bytecode has no verifier at load time, so loading arbitrary bytecode is effectively arbitrary code execution [Inferred].
- If the launcher ran with administrator privileges, the malware gets the same privileges [Reported] (report Section 3.6). Even if an anti-cheat driver must be installed, a launcher that always runs as administrator should be avoided.

**Account takeover and cash-out**
- NIKKE account information and browser-stored information were theft targets [Reported] (BleepingComputer).
- It is safest to treat accounts that ran the launcher after 9.27 15:41 as subject to bulk session expiry and forced re-login [Inferred].
- Accounts logged in with stolen sessions show patterns of virtual currency being spent or account information being changed right after a device or IP range change. Search retroactively for this pattern over the incident period [Inferred].
- Given that it targeted wallet extensions, cloud and GitHub credentials, other assets on the PC may have been the main target rather than game accounts [Inferred].
- If game company developers or QA staff ran the launcher on company PCs, internal credentials are also at risk. An internal infection check is needed [Inferred].

**Cheats and gold-farming perspective**
- This attack code used the launcher's native functions as they were [Reported] (BleepingComputer). That means the structure would have let cheat makers use the same JS bridge to load code with the launcher's privileges [Inferred].
- Treat the launcher bridge API as an external attack surface and include it in penetration testing scope.

## 8. Sources

- Digital Daily, Level Infinite apologizes (2026.11.5): https://www.ddaily.co.kr/page/view/2026110511320118084
- BleepingComputer, NIKKE launcher hacked (2026.11.4): https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/
- MTN, NIKKE hacking suspicions (2026.11.4): https://news.mtn.co.kr/article/2026110410574629035
- Report: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)" Sections 3.6, Chapters 4, 7, 9 (parts citing the researcher's GitHub report)
