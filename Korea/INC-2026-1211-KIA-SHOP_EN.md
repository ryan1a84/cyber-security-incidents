# [Incident Record] Kia (Kia Shop)

> Summary: About 900,000 people (reported), including vehicle identification numbers. Via the cloud infrastructure of a shopping mall solution.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-KIA-SHOP |
| Target | Kia (기아) (Kia Shop (기아샵)) |
| Category | Domestic |
| Occurred | 12.4 |
| Disclosed | 12.11 |
| Type | Supply chain (cloud) |
| Damage | About 900,000 people (reported), including vehicle identification numbers |
| Cause | Via the cloud infrastructure of a shopping mall solution |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-21 |

## 1. Incident Overview

- Reported as downstream damage from the NHN Cloud breach [Official/Reported]
- After the intrusion on the evening of December 4, the DB was extracted in about 1 minute and sent out over about 8 hours overnight [Official].
- The cloud provider gave notice on the night of December 6, and Kia was notified on December 9 [Official].
- Like Incross (인크로스), the company did not detect the exfiltration itself, and it took about 3 days from the provider's notice to confirmation by the customer company [Inferred].

## 2. Attack Techniques

- Kia Shop is operated by NHN Commerce and ran on NHN Cloud. [Reported] ([Money Today (머니투데이), Data of 900,000 Kia Shop customers leaked (2026.12.11)](https://www.mt.co.kr/en/industry/2026/12/11/2026121117270828822))
- The parent breach involved planting malware in the hypervisor via NVIDIA GPU driver vulnerabilities. [Reported] ([Segye Ilbo (세계일보) (Yonhap), Breach spreads from Gwangju to Pangyo (2026.12.9)](https://www.segye.com/newsView/20261209501966))
- On 12.19 NHN Cloud revised its notice and removed the GPU driver vulnerability. It now says an unauthorized access attempt exposed some credentials and a malicious script was run. [Reported] ([Dailysecu (데일리시큐), NHN Cloud corrects breach notice… GPU vulnerability removed, customer data leak confirmed (2026.12.20)](https://www.dailysecu.com/news/articleView.html?idxno=210377))
- The intrusion into the Gwangju region spread to the Pangyo region over the remote management network. [Reported] ([Yonhap News (연합뉴스), Warning from the NHN Payco hack… if the cloud is breached, customer companies are at risk too (2026.12.9)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1451355))
- NHN Cloud turned off the compromised management tool API and revoked permissions suspected of being leaked. [Official] ([BleepingComputer, NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12.7)](https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach))
- BleepingComputer reported that the actually exploited vulnerability (CVE) has not yet been identified. [Reported] ([BleepingComputer, NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12.7)](https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach))
- The possibility that the AI penetration testing tool 'ARTEX' was used in the attack has been raised. [Inferred] ([Yonhap News, Warning from the NHN Payco hack… if the cloud is breached, customer companies are at risk too (2026.12.9)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1451355))
- Kia's internal network was not directly breached, and NHN Commerce replaced all related credentials. [Official] ([Money Today, Data of 900,000 Kia Shop customers leaked (2026.12.11)](https://www.mt.co.kr/en/industry/2026/12/11/2026121117270828822))

## 3. Prevention Checkpoints

- **Cloud outsourcing:** Check the patch status and network segmentation of the cloud used by the operator.
- **DB exfiltration:** Monitor outbound traffic to catch external transfers lasting 8 hours.
- **Breach notification:** Have a procedure to check for exfiltration on the same day a provider's notice is received. (based on inferred path)

## References

- Global Economic (글로벌이코노믹) / Money Today, About 900,000 Kia Shop users leaked (2026.12.11)
- Money Today, Data of 900,000 Kia Shop customers leaked (2026.12.11): https://www.mt.co.kr/en/industry/2026/12/11/2026121117270828822
- Segye Ilbo (Yonhap), Breach spreads from Gwangju to Pangyo (2026.12.9): https://www.segye.com/newsView/20261209501966
- Yonhap News, Warning from the NHN Payco hack… if the cloud is breached, customer companies are at risk too (2026.12.9): https://www.koreancenter.or.kr/news/articleView.html?idxno=1451355
- BleepingComputer, NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12.7): https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach
- Dailysecu (데일리시큐), NHN Cloud corrects breach notice… GPU vulnerability removed, customer data leak confirmed (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210377

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
