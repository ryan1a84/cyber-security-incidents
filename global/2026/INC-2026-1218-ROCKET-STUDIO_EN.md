# [Incident Record] Rocket Studio (game developer, Japan)

> Summary: Possible leak of up to 538 names, phones and emails of staff and contractors. File server accessed and encrypted; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-ROCKET-STUDIO |
| Target | Rocket Studio (game developer, Japan) |
| Category | Overseas Game Company |
| Occurred | 2021.02.02 / 2025.02.08 |
| Disclosed | 12.18 |
| Type | Ransomware |
| Damage | Possible leak of up to 538 names, phones and emails of staff and contractors |
| Cause | File server accessed and encrypted; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 2021.2.2: Part of the file server was encrypted. A second intrusion and encryption came on 2025.2.8, when files with personal data were likely taken. [Reported]
- 2026.9.20: Found during a server handover. Police were told on 9.25 and the Japanese PPC on 9.30. [Reported]
- 12.18: The company announced it. [Reported]

## 2. Attack Techniques

- The file server was encrypted twice, unnoticed for about 5 years 7 months and 1 year 7 months. The path is undisclosed. [Reported] ([Security Taisaku Lab, ゲーム開発のロケットスタジオ、2021年と2025年のランサムウェア被害が2026年に判明 (2026.12)](https://rocket-boys.co.jp/security-measures-lab/rocket-studio-ransomware-delayed-detection-538-202612/))
- The intrusion method and flaw type are undisclosed. [Reported] ([Security Taisaku Lab, ゲーム開発のロケットスタジオ、2021年と2025年のランサムウェア被害が2026年に判明 (2026.12)](https://rocket-boys.co.jp/security-measures-lab/rocket-studio-ransomware-delayed-detection-538-202612/))
- Where we looked: Security Taisaku Lab.

## 3. Prevention Checkpoints

- **File servers:** Alert on mass file changes or encryption and assign an owner.
- **Handover:** Check logs and backups at every server handover.

## References

- Security Taisaku Lab, ゲーム開発のロケットスタジオ、2021年と2025年のランサムウェア被害が2026年に判明 (2026.12): https://rocket-boys.co.jp/security-measures-lab/rocket-studio-ransomware-delayed-detection-538-202612/

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
