# [Incident Record] Okinawa Prefectural College of Nursing (Japan)

> Summary: Academic affairs support system servers encrypted by ransomware, system unusable. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0108-OKINAWA-NURSING |
| Target | Okinawa Prefectural College of Nursing (Japan) |
| Category | Overseas |
| Occurred | 2025.12.22 |
| Disclosed | 1.8 |
| Type | Ransomware |
| Damage | Academic affairs support system servers encrypted and unusable |
| Cause | Ransomware infection, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Okinawa Prefectural College of Nursing announced on January 8 that its academic affairs support system servers were encrypted by ransomware [Official]. It did not disclose the intrusion path or whether data was leaked.

## 2. Attack Techniques

- On the morning of December 22, 2025, the academic affairs support system became unusable. [Official] ([ScanNetSecurity, Ransomware attack on Okinawa Prefectural College of Nursing; academic affairs support system unusable (2026.1)](https://scan.netsecurity.ne.jp/article/2026/01/23/54468.html))
- An investigation by an external firm revealed that files on the servers making up the system had been encrypted by ransomware. [Official] ([ScanNetSecurity, Ransomware attack on Okinawa Prefectural College of Nursing; academic affairs support system unusable (2026.1)](https://scan.netsecurity.ne.jp/article/2026/01/23/54468.html))
- The intrusion method and vulnerability type are undisclosed. Where we looked: ScanNetSecurity January unauthorized access list and article (citing the college's first announcement).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the remote maintenance paths of the academic system outsourced vendor and VPN equipment.
- **Recovery readiness:** Keep offline backups of grade and enrollment data, and measure recovery time during the semester in advance.

## References

- ScanNetSecurity, Ransomware attack on Okinawa Prefectural College of Nursing; academic affairs support system unusable (2026.1): https://scan.netsecurity.ne.jp/article/2026/01/23/54468.html
- ScanNetSecurity, January 2026 data leak incidents by cause, article list: unauthorized access (2026.1): https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
