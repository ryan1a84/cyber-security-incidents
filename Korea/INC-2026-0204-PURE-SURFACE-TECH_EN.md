# [Incident Record] Pure Surface Technology (피에스테크놀러지) (ULVAC Korean subsidiary)

> Summary: Files on some servers and PCs encrypted, leakage undisclosed. Ransomware infection, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0204-PURE-SURFACE-TECH |
| Target | Pure Surface Technology (ULVAC Korean subsidiary) |
| Category | Domestic |
| Occurred | 1.10 |
| Disclosed | 2.4 |
| Type | Ransomware |
| Damage | Files on some servers and PCs encrypted, leakage undisclosed |
| Cause | Ransomware infection, intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 1.10: The Korean subsidiary Pure Surface Technology found that files stored on servers and PCs had been encrypted. [Official]
- 2.4: The parent company ULVAC announced it was confirmed as a ransomware attack. It said it blocked external server communications, stopped using suspicious devices, fully separated the subsidiary from the group network, is investigating and recovering with outside experts, and reported to the relevant Korean authorities. No impact on other group companies was confirmed. [Official]

## 2. Attack Techniques

- Files on some servers and PCs were encrypted, and the company confirmed it as a ransomware attack. The ransomware type, intrusion path and whether data was exfiltrated have not been disclosed. [Official] ([ULVAC, Notice of ransomware attack on Korean consolidated subsidiary (2026.2.4)](https://www.ulvac.co.jp/en/news/20260203a/))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: ULVAC notice; Korean media search (no related reports found)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Korean entities whose networks connect to an overseas parent should keep group network separation in place at all times, and first check multi-factor authentication on VPN/remote access accounts and patch status of externally exposed devices.
- **Cause undisclosed:** Keep server/PC backups in a network-separated location and run recovery drills, and retain external communication logs so that data exfiltration can be verified.

## References

- ULVAC, Notice of ransomware attack on Korean consolidated subsidiary (2026.2.4): https://www.ulvac.co.jp/en/news/20260203a/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
