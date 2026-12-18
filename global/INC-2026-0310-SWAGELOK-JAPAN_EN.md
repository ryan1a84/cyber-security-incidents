# [Incident Record] Swagelok FST Japan (Japan)

> Summary: Piping components company lost phone and email to ransomware and halted orders and shipments. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0310-SWAGELOK-JAPAN |
| Target | Swagelok FST Japan (Japan) |
| Category | Overseas |
| Occurred | 3.10 |
| Disclosed | 3.10 |
| Type | Ransomware |
| Damage | Phone, email and fax down, orders and shipments fully halted |
| Cause | Ransomware infection, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Swagelok FST Japan announced an internal network outage on March 10 and said on March 13 that it was a ransomware attack [Official].
- It then resumed shipping operations in stages [Official].

## 2. Attack Techniques

- On March 10, an internal network system outage cut phone, email and fax, and that afternoon all operations including orders and shipments were halted. [Official] ([ScanNetSecurity, Swagelok FST Japan ransomware attack, phased resumption of shipments (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/25/54903.html))
- On March 13 it announced that the cause was ransomware, but did not disclose the attacking group or intrusion path. [Reported] ([ScanNetSecurity, Swagelok FST Japan ransomware attack, phased resumption of shipments (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/25/54903.html))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: ScanNetSecurity report, company notice (could not open the PDF body).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking VPN appliance patch status and MFA on remote access accounts.
- **Business continuity:** Prepare offline backups of order and shipping systems and manual processing procedures in advance.

## References

- ScanNetSecurity, Swagelok FST Japan ransomware attack, phased resumption of shipments (2026.3.25): https://scan.netsecurity.ne.jp/article/2026/03/25/54903.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
