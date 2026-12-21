# [Incident Record] Incross (인크로스) (outsourced operator of SKT T Deal, 티딜)

> Summary: Undisclosed; point history. Unauthorized command execution due to the NHN Cloud breach.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-INCROSS |
| Target | Incross (outsourced operator of SKT T Deal) |
| Category | Domestic |
| Occurred | 12.4 |
| Disclosed | 12.11 |
| Type | Supply chain (cloud) |
| Damage | Undisclosed; point history |
| Cause | Unauthorized command execution due to the NHN Cloud breach |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-21 |

## 1. Incident Overview

- Downstream impact of the NHN Cloud breach [Official]
- On December 4–5, unauthorized commands were executed on production servers and data was exfiltrated.
- The company only learned of it after notification from NHN Cloud on December 7. It did not detect it on its own until the cloud provider told it [Inferred].

## 2. Attack Techniques

- Upstream, NHN Cloud recorded the first intrusion attempt around 05:25 on November 29. [Reported] ([Yonhap News (연합뉴스) (reprinted by Korean Center), NHN Cloud Gwangju data center hacked (2026.12.7)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1450287))
- The attacker penetrated containers in the Gwangju region through an NVIDIA GPU driver vulnerability. [Official] ([Yonhap News (reprinted by Korean Center), NHN Cloud Gwangju data center hacked (2026.12.7)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1450287))
- On 12.19 NHN Cloud revised its notice and removed the GPU driver vulnerability. It now says an unauthorized access attempt exposed some credentials and a malicious script was run. [Reported] ([Dailysecu (데일리시큐), NHN Cloud corrects breach notice… GPU vulnerability removed, customer data leak confirmed (2026.12.20)](https://www.dailysecu.com/news/articleView.html?idxno=210377))
- The infected hypervisor became the intrusion path and the compromise spread to customers' virtual servers. [Reported] ([Yonhap News (reprinted by Korean Center), The warning of the NHN Payco hack… if the cloud is breached, customers are at risk too (2026.12.9)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1451355))
- NHN Cloud blocked the compromised management tool API and revoked the leaked privileges. [Official] ([BleepingComputer, Hackers exploit NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12)](https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach))
- Customers were advised to check for communication with 84.32.70[.]155 and 66.165.226[.]43. [Official] ([BleepingComputer, Hackers exploit NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12)](https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach))
- Incross received the notification at 10:10 on December 7 and confirmed the server compromise through its own check. [Reported] ([Dailysecu (데일리시큐), Incross also hit in aftermath of NHN Cloud hack (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210163))

## 3. Prevention Checkpoints

- **Production server commands:** Monitor command execution that passes through cloud management tools with your own logs as well.
- **Attacker IP communication:** Check production servers for communication history with the attacker IPs that NHN Cloud announced.

## References

- Dailysecu, Incross T Deal leak (2026.12.11): https://www.dailysecu.com/news/articleView.html?idxno=210163
- Yonhap News (reprinted by Korean Center), NHN Cloud Gwangju data center hacked (2026.12.7): https://www.koreancenter.or.kr/news/articleView.html?idxno=1450287
- Yonhap News (reprinted by Korean Center), The warning of the NHN Payco hack… if the cloud is breached, customers are at risk too (2026.12.9): https://www.koreancenter.or.kr/news/articleView.html?idxno=1451355
- BleepingComputer, Hackers exploit NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12): https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach
- Dailysecu (데일리시큐), NHN Cloud corrects breach notice… GPU vulnerability removed, customer data leak confirmed (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210377

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
