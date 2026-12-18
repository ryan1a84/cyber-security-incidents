# [Incident Record] Medica Publishing (メディカ出版) (Japan)

> Summary: Ransomware at a medical education publisher halted ordering and shipping; personal data leak confirmed. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0317-MEDICA |
| Target | Medica Publishing (Japan) |
| Category | Overseas |
| Occurred | 3.13 |
| Disclosed | 3.17 |
| Type | Ransomware |
| Damage | Ordering, shipping and inquiry operations halted; leak of personal and transaction data confirmed |
| Cause | Ransomware attack, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Medica Publishing, a publisher of education materials for doctors and nurses, announced ransomware damage on March 17 [Official].
- It noticed through a system failure early on March 13; product ordering and shipping and the inquiry desk stopped [Reported].
- It confirmed that some personal and transaction data held by the company and its affiliates had leaked outside [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([ScanNetSecurity, Ransomware attack on Medica Publishing, ordering, shipping and inquiry desk halted (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/27/54924.html))
- Where we looked: ScanNetSecurity article summarizing Medica Publishing's announcement. [Reported] ([ScanNetSecurity, Ransomware attack on Medica Publishing, ordering, shipping and inquiry desk halted (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/27/54924.html))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking patches on VPN and remote access devices and MFA on accounts (a common path in Japanese ransomware incidents).
- **Business recovery:** Prepare offline backups and manual procedures for ordering and shipping systems to shorten outages.

## References

- ScanNetSecurity, Ransomware attack on Medica Publishing, ordering, shipping and inquiry desk halted (2026.3.27): https://scan.netsecurity.ne.jp/article/2026/03/27/54924.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
