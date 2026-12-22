# [Incident Record] Actionpower (액션파워) (Daglo (다글로))

> Summary: App and web services down for about 19 hours; some source code and employee files published. Attack by the ransomware group Crypto24; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0408-DAGLO |
| Target | Actionpower (Daglo) |
| Category | Domestic |
| Occurred | 3.22 |
| Disclosed | 4.8 |
| Type | Ransomware |
| Damage | App and web services down for about 19 hours; some source code and employee files published |
| Cause | Attack by the ransomware group Crypto24; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Attack by the ransomware group Crypto24; intrusion path undisclosed
- 3.22 12:12 anomaly detected; intruder account blocked, then services halted; fully restored by 8 a.m. on 3.23 [Reported]
- 3.27 listed as a victim on the dark web; the attacker claimed to have stolen 450GB and published samples [Reported]
- The company said no user data was leaked, reissued all authentication keys, and reported to KISA and the PIPC [Official]

## 2. Attack Techniques

- The intruding account was blocked within about one hour of anomaly detection. [Reported] ([ZDNet Korea (지디넷코리아), Ransomware Crypto24 attacks AI voice startup Actionpower (2026.4.8)](https://zdnet.co.kr/view/?no=20260408134935))
- Crypto24 claimed to have obtained AI source code and infrastructure access credentials such as AWS keys. [Claimed] ([ZDNet Korea, Ransomware Crypto24 attacks AI voice startup Actionpower (2026.4.8)](https://zdnet.co.kr/view/?no=20260408134935))
- The published sample contained access files and passwords dated February 23, 2026. [Reported] ([ZDNet Korea, Ransomware Crypto24 attacks AI voice startup Actionpower (2026.4.8)](https://zdnet.co.kr/view/?no=20260408134935))
- The company said production keys are managed separately in the cloud and are safe, and that the sample keys were for internal development and domain verification. [Official] ([ZDNet Korea, Ransomware Crypto24 attacks AI voice startup Actionpower (2026.4.8)](https://zdnet.co.kr/view/?no=20260408134935))
- Actionpower is Crypto24's first Korean victim (45 victims in total as of April 2). [Reported] ([ZDNet Korea, Ransomware Crypto24 attacks AI voice startup Actionpower (2026.4.8)](https://zdnet.co.kr/view/?no=20260408134935))
- Trend Micro analyzed that Crypto24 disables EDR (a RealBlindingEDR variant) using stolen administrator privileges (not confirmed for this incident). [Inferred] ([Trend Micro, Crypto24 ransomware stealth attacks (2025.8)](https://www.trendmicro.com/en_us/research/25/h/crypto24-ransomware-stealth-attacks.html))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review accounts with access to development infrastructure and where cloud keys are stored.
- **Development keys:** Remove passwords and authentication keys stored in plaintext in access files.

## References

- ZDNet Korea, Ransomware Crypto24 attacks AI voice startup Actionpower (2026.4.8): https://zdnet.co.kr/view/?no=20260408134935
- Digital Daily (디지털데일리), Daglo halted by ransomware… no user data leaked (2026.4.10): https://www.ddaily.co.kr/page/view/2026041011194159703
- Trend Micro, Crypto24 ransomware stealth attacks (2025.8): https://www.trendmicro.com/en_us/research/25/h/crypto24-ransomware-stealth-attacks.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
