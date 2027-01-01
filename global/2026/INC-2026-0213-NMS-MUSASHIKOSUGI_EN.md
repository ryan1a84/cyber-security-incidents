# [Incident Record] Nippon Medical School Musashi Kosugi Hospital (Japan)

> Summary: Data of about 130,000 patients and staff leaked; nurse call server encrypted. Ransomware after intrusion through a VPN device for medical equipment maintenance.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0213-NMS-MUSASHIKOSUGI |
| Target | Nippon Medical School Musashi Kosugi Hospital (Japan) |
| Category | Overseas |
| Occurred | 1.26 |
| Disclosed | 2.13 |
| Type | Ransomware |
| Damage | Data of about 130,000 patients and staff leaked; nurse call server encrypted |
| Cause | Ransomware after intrusion through a VPN device for medical equipment maintenance |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Nippon Medical School Musashi Kosugi Hospital announced that personal data of about 130,000 patients and staff was leaked in a ransomware attack [Official]. The entry point was a VPN device for maintaining medical equipment (vital-sign monitors) [Official].

## 2. Attack Techniques

- On January 26, the attacker intruded through the maintenance VPN device of the patient vital-sign monitoring system. [Official] ([INTERNET Watch, Nippon Medical School Musashi Kosugi Hospital announces details of ransomware damage and countermeasures (2026.3)](https://internet.watch.impress.co.jp/docs/news/2090217.html))
- On January 29, the attacker went through ward terminals and exfiltrated the nurse call server's DB; the incident came to light on the early morning of February 9 when nurse call terminals failed. [Official] ([INTERNET Watch, Nippon Medical School Musashi Kosugi Hospital announces details of ransomware damage and countermeasures (2026.3)](https://internet.watch.impress.co.jp/docs/news/2090217.html))
- An investigation by the nurse call vendor confirmed ransomware infection of the server, and the first notice was issued on February 13. [Official] ([ScanNetSecurity, Intrusion via a VPN device for medical equipment maintenance – ransomware attack on Nippon Medical School Musashi Kosugi Hospital (2026.2)](https://scan.netsecurity.ne.jp/article/2026/02/18/54648.html))
- Because the nurse call server automatically received and stored basic patient data regardless of admission status, the damage grew from an initial 10,000 to 130,000 people. [Official] ([INTERNET Watch, Nippon Medical School Musashi Kosugi Hospital announces details of ransomware damage and countermeasures (2026.3)](https://internet.watch.impress.co.jp/docs/news/2090217.html))
- As prevention measures it announced regular inspection and patching of VPN devices, restriction of connection sources, and changes to PC administrator passwords, but did not disclose the specific method by which the VPN was breached. [Reported] ([INTERNET Watch, Nippon Medical School Musashi Kosugi Hospital announces details of ransomware damage and countermeasures (2026.3)](https://internet.watch.impress.co.jp/docs/news/2090217.html))

## 3. Prevention Checkpoints

- **Maintenance VPN:** Put remote access devices for medical equipment vendors on the asset inventory and apply patching, source IP restrictions and MFA.
- **Catching it earlier:** Detect and block connections from the maintenance network to ward terminals and servers (based on inferred path).
- **Reducing damage:** Narrow integration scope so that patient data does not accumulate more than needed in auxiliary systems such as nurse call.

## References

- ScanNetSecurity, Intrusion via a VPN device for medical equipment maintenance – ransomware attack on Nippon Medical School Musashi Kosugi Hospital (2026.2): https://scan.netsecurity.ne.jp/article/2026/02/18/54648.html
- INTERNET Watch, Nippon Medical School Musashi Kosugi Hospital announces details of ransomware damage and countermeasures (2026.3): https://internet.watch.impress.co.jp/docs/news/2090217.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
