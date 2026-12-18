# [Incident Record] Nanum and Nanum (나눔과나눔)

> Summary: Undisclosed; bereaved families' resident registration numbers, etc. NAS two-factor authentication bypass presumed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1129-NANUM |
| Target | Nanum and Nanum |
| Category | Domestic |
| Occurred | 11.26 |
| Disclosed | 11.29 |
| Type | NAS privilege takeover |
| Damage | Undisclosed; bereaved families' resident registration numbers, etc. |
| Cause | NAS two-factor authentication bypass presumed |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Inferred] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- The attacker obtained admin privileges on a Synology NAS used for backups and installed a remote access program [Official]. It was breached even though two-factor authentication was in use, so an authentication bypass vulnerability is suspected, but the specific vulnerability has not been identified [Inferred].

## 2. Attack Techniques

- There is no trace of file exfiltration, but the attacker could access the entire storage device. [Official] ([Dailysecu (데일리시큐), Nanum and Nanum hacked (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210165))
- The NAS model, DSM version and name of the installed remote access tool were not disclosed. [Reported] ([Dailysecu, Nanum and Nanum hacked (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210165))
- Reported to KISA and the PIPC on November 27, announced on the 29th and revised on December 2. [Official] ([Dailysecu, Nanum and Nanum hacked (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210165))

## 3. Prevention Checkpoints

- **Backup NAS:** Block external exposure of the admin interface and keep the operating system (DSM) patched. (based on inferred path)
- **Remote access tools:** Detect remote access programs newly installed on the NAS.
- **Bereaved families' resident registration numbers:** Store files containing resident registration numbers encrypted.

## References

- Dailysecu, Nanum and Nanum hacked (2026.12.11): https://www.dailysecu.com/news/articleView.html?idxno=210165

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
