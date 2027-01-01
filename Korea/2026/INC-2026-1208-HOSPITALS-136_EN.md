# [Incident Record] 136 medical institutions

> Summary: 5 encrypted, clinics closed. Abuse of an EMR maintenance company's remote access path.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1208-HOSPITALS-136 |
| Target | 136 medical institutions |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.8 |
| Type | Ransomware (supply chain) |
| Damage | 5 encrypted, clinics closed |
| Cause | Abuse of an EMR maintenance company's remote access path |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official (investigation)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Attack sequence as announced by police [Official].

## 2. Detailed Analysis (3.5 Ransomware (Manufacturing, Shipping, Healthcare))

- **LG Energy Solution:** Global production stopped for about 87 hours as networks were preemptively cut to block spread. Details are covered separately in 3.7.
- **Shipping and ports:** N0n posted 38 companies at once, and since 21 or more are customers of the same shipping software company, entry via a single supplier is widely suggested (unconfirmed). This group is known to often intrude using accounts stolen by infostealers.
- **136 medical institutions:** Customer hospitals were infected in a chain through one medical information system maintenance company. A case where the remote maintenance path became the attack path as-is.
- The Ministry of Science and ICT (MSIT) said that as ransomware-as-a-service (RaaS) and initial access brokers (IAB) divide the work, a structure of buying stolen accounts and remote access rights to attack has taken hold.

## 3. Attack Techniques

- The ransomware is NightSpire, a double-extortion type that exfiltrates data and then encrypts it. [Official] ([ZDNet Korea (지디넷코리아), Korean National Police Agency recovers 6.27 million files at 5 hospitals (2026.12.9)](https://zdnet.co.kr/view?no=20261209124544))
- Initial access was gained by attacking vulnerabilities in exposed DBs and security appliances and by stealing remote access credentials kept by the company. [Official] ([ZDNet Korea, Korean National Police Agency recovers 6.27 million files at 5 hospitals (2026.12.9)](https://zdnet.co.kr/view?no=20261209124544))
- Some companies allowed external access without security appliances and stored remote management account credentials on PCs. [Official] ([Financial News (파이낸셜뉴스), Hackers hit hospitals and demand 10% of annual revenue (2026.12.8)](https://www.fnnews.com/news/202612081053554432))
- The attackers installed a remote control program on the company's systems and spread ransomware to customer hospitals through the company's access path. [Official] ([ZDNet Korea, Korean National Police Agency recovers 6.27 million files at 5 hospitals (2026.12.9)](https://zdnet.co.kr/view?no=20261209124544))
- After stealing admin accounts and moving laterally to internal servers, they mainly encrypted EMR, PACS and OCS. [Official] ([Financial News, Hackers hit hospitals and demand 10% of annual revenue (2026.12.8)](https://www.fnnews.com/news/202612081053554432))
- Active since early 2025; police distributed an advisory with indicators of compromise (7 IPs, 4 emails, 17 hashes) to related agencies, medical institutions and about 6,100 KISA C-TAS members. [Official] ([ZDNet Korea, Korean National Police Agency recovers 6.27 million files at 5 hospitals (2026.12.9)](https://zdnet.co.kr/view?no=20261209124544))
- In overseas cases, NightSpire used AnyDesk, Chrome Remote Desktop and MEGASync exfiltration after RDP access. [Reported] ([Huntress, Leveling Up with NightSpire Ransomware (2026.4.7)](https://www.huntress.com/blog/nightspire-ransomware))

## 4. Prevention Checkpoints

- **Maintenance access:** Open remote access for EMR maintenance only on request instead of keeping it always open.
- **Remote management accounts:** Remove hospital remote management accounts stored on vendor PCs and add MFA.
- **Remote control tools:** Detect remote control programs newly installed on hospital servers.

## References

- Seoul Shinmun (서울신문), Hospital ransomware (2026.12.8): https://seoul.co.kr/news/society/2026/12/08/20261208500137
- Dailymedi (데일리메디), Ransomware attack on Chonnam National University Hospital… PACS temporarily paralyzed (2026.1.27): https://www.dailymedi.com/news/news_view.php?wr_id=933361
- ZDNet Korea, Korean National Police Agency recovers 6.27 million files at 5 hospitals (2026.12.9): https://zdnet.co.kr/view?no=20261209124544
- Financial News, Hackers hit hospitals and demand 10% of annual revenue (2026.12.8): https://www.fnnews.com/news/202612081053554432
- Huntress, Leveling Up with NightSpire Ransomware (2026.4.7): https://www.huntress.com/blog/nightspire-ransomware

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
