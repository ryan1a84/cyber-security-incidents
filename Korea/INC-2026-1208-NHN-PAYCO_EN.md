# [Incident Record] NHN PAYCO (NHN페이코) (NHN Cloud)

> Summary: About 6.06 million people, some resident registration numbers. Cloud breach spread to the management network; the GPU explanation was removed in the 12.19 corrected notice (3.1).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1208-NHN-PAYCO |
| Target | NHN PAYCO (NHN Cloud) |
| Category | Domestic |
| Occurred | 12.5 |
| Disclosed | 12.8 |
| Type | Supply chain (cloud) |
| Damage | About 6.06 million people, some resident registration numbers |
| Cause | Cloud breach spread to the management network; GPU explanation removed in the 12.19 corrected notice (3.1) |
| Impact Scale | Large |
| Attack Cost | High (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-21 |

## 1. Incident Overview (Report 3.1 NHN Cloud → PAYCO (supply chain, cloud))

- **Course of events [Official]:**
  - November 24–25: NHN subsidiary Wafflat (와플랫) was separately breached due to inadequate API access control on its admin system (link to this incident unconfirmed) [Reported]
  - November 29 ~ December 5: Breach of the Gwangju National AI Data Center, spreading to the network-connected Pangyo center
  - Around 2–6 p.m. on December 5: Data leak at PAYCO, which uses Pangyo
  - December 6: PAYCO became aware
  - December 7: NHN Cloud announcement
  - 10:10 on December 7: Breach notification to client Incross (인크로스). Data had already been exfiltrated from Incross's operating servers on December 4–5
  - December 8: PAYCO announcement
  - December 11: Incross (processing for SKT T deal) leak notice
  - December 11: Kia Shop (built on NHN Commerce Shopby) leak notice for about 900,000 people. Exfiltrated December 4–5, became aware on December 6 through a cloud provider notification
- **Cause:** Around 05:25 on November 29, the Gwangju region container environment was breached through an NVIDIA GPU driver vulnerability [Official].
  - The specific vulnerability has not been identified. BleepingComputer named five high-severity GPU driver vulnerabilities (code execution, privilege escalation) disclosed on September 30 as candidates [Reported].
  - There are reports that patches were not properly applied [Reported].
  - **12.19 correction:** NHN Cloud revised its notice and removed the GPU driver vulnerability and the Gwangju region breach. It now says an outsider's unauthorized access attempt exposed some credentials and a malicious script was uploaded to and run on some systems. It did not say whether the GPU flaw was ruled out as the cause or another entry path was found [Reported].
  - The company explained that some resident registration numbers and accounts were leaked in encrypted form and the decryption keys were not leaked [Official].
- **Spread path:**
  - Gwangju region: Spread from containers to some hypervisors, and one operations management tool was compromised, so the company suspended its API [Official].
  - Pangyo region: The company said it spread via a "specific path" [Official], which was reported to be the data center remote management network [Reported].
  - PAYCO: After obtaining admin privileges, the attacker installed malware in the server management area and exfiltrated the DB from 14:00 to 18:00 on December 5 [Official].
- **Why it was not stopped [Inferred]:**
  - Hypervisor isolation was breached.
  - The remote management network became a path for lateral movement between regions.
  - It went undetected and unblocked for about 6 days from initial breach to exfiltration.
  - There are reports that an AI penetration testing tool's management screen was found at an external IP that clients were asked to check their communication history against, but it has not been established as the direct cause.
- **Lessons:**
  - Patching of AI infrastructure (GPU servers) tends to lag behind regular servers (based on the explanation before the 12.19 correction).
  - With a flat network where inter-data-center networks are not separated, a breach in one spreads to clients at other centers.
  - Damage to other clients also came to light.
    - Incross: Leak notice on December 11 [Official]
    - Cygames (Japan): On December 10, announced a breach of management servers at NHN Techorus (NHN's Japanese affiliate). A link to this incident has not been confirmed [Official].
    - Kia Shop: On the same day, announced a leak of about 900,000 people via a cloud provider's facilities. The provider's name was not disclosed; media reported it as fallout from NHN Cloud [Official/Reported].
    - 12.19 corrected notice: customers' own investigations confirmed leaks of personal data handled by some customers (the first notice said no leak was confirmed). The number of customers, items and people were not disclosed [Reported].

## 2. Attack Techniques

- At 18:40 on 12.19 the company revised its notice, deleting the GPU driver vulnerability and Gwangju region breach and saying instead that an unauthorized access attempt exposed some credentials and a malicious script was uploaded and run. The explanation of external communication traces on customer VMs above the compromised hypervisor is unchanged. The first entry path and how credentials were exposed remain open. [Reported] ([Dailysecu (데일리시큐), NHN Cloud corrects breach notice… GPU vulnerability removed, customer data leak confirmed (2026.12.20)](https://www.dailysecu.com/news/articleView.html?idxno=210377))
- The company disclosed two attacking IPs (84.32.70[.]155, 66.165.226[.]43) and asked clients to check their communications. [Official] ([BleepingComputer, Hackers exploit NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12)](https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach))
- Traces of external communication were found on some customer instances on the breached hypervisors. [Official] ([Byline Network (바이라인네트워크), NHN Cloud breach notice (2026.12.7)](https://byline.network/2026/12/7-544/))
- Nodes used as attack relays were isolated by cutting power, and privileges deemed leaked were deleted. [Official] ([Byline Network, NHN Cloud breach notice (2026.12.7)](https://byline.network/2026/12/7-544/))
- On December 4, the Pyeongchon (KR2) region had a separate DDoS causing console/API outages. [Reported] ([BleepingComputer, Hackers exploit NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12)](https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach))
- The possible use of the AI penetration testing tool 'ARTEX' was raised but is unconfirmed. [Inferred] ([Segye Ilbo (세계일보), Breach spreads from Gwangju to Pangyo… public infrastructure safety also in focus (2026.12.9)](https://www.segye.com/newsView/20261209501966))
- The local government said no damage was confirmed in the Gwangju public service zone because it is a separate network. [Official] ([Segye Ilbo, Breach spreads from Gwangju to Pangyo… public infrastructure safety also in focus (2026.12.9)](https://www.segye.com/newsView/20261209501966))

## 3. Prevention Checkpoints

- **Credentials:** Limit where operations tool and hypervisor credentials are used, and replace them at the first sign of exposure. Keep patching GPU server drivers on the same cycle as regular servers.
- **Remote management network:** Separate inter-region remote management networks to prevent spread. (based on inferred path)
- **Operations management tools:** Immediately detect unusual calls to management tool APIs.

## References

- Hankyoreh (한겨레) (published by Supple), NHN PAYCO leak (2026.12.8): https://supple.kr/news/cmxehnmj1zcjfdgw0o9knzemf
- News1 (뉴스1), NHN Cloud hacking domino (2026.12.8): https://www.news1.kr/it-science/internet-platform/6379840
- ZDNet Korea, How the PAYCO leak happened (2026.12.8): https://zdnet.co.kr/view?no=20261208144634
- Herald Business (헤럴드경제), NHN Cloud spread across regions (2026.12.9): https://biz.heraldcorp.com/article/10963213
- BleepingComputer, Hackers exploit NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12): https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach
- Byline Network, NHN Cloud breach notice (2026.12.7): https://byline.network/2026/12/7-544/
- Segye Ilbo, Breach spreads from Gwangju to Pangyo… public infrastructure safety also in focus (2026.12.9): https://www.segye.com/newsView/20261209501966
- Dailysecu (데일리시큐), NHN Cloud corrects breach notice… GPU vulnerability removed, customer data leak confirmed (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210377

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
