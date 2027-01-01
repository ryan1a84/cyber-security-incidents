# [Incident Record] Downies Collectables (Downies, Australia)

> Summary: Abnormal network activity confirmed at Australian coin and collectibles seller. Ransomware group Settra claims theft of 500GB.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0723-DOWNIES-COLLECTABLES |
| Target | Downies Collectables (Downies, Australia) |
| Category | Overseas |
| Occurred | 7.6 |
| Disclosed | 7.23 |
| Type | Ransomware |
| Damage | Abnormal network activity, theft of 500GB claimed |
| Cause | Network intrusion (claimed by Settra), path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Australian collectibles seller Downies found suspicious activity on its network on July 6 and said it believes this is linked to a dark web leak site posting [Official].
- It is investigating with forensic experts and has notified government and law enforcement. It has not yet disclosed what data was taken.

## 2. Attack Techniques

- The company confirmed suspicious network activity on July 6 and said it "believes it is linked to, but is not yet certain about," the leak site posting. [Official] ([Cyber Daily, Downies Collectables investigating dark web claims (2026.07)](https://www.cyberdaily.au/security/13945-exclusive-downies-collectables-investigating-darkweb-claims))
- Settra listed Downies on its leak site on July 21 and claimed to have extracted over 500GB, including financial data and staff payroll files. [Claimed] ([Cyber Daily, Downies Collectables investigating dark web claims (2026.07)](https://www.cyberdaily.au/security/13945-exclusive-downies-collectables-investigating-darkweb-claims))
- Settra has been active since June 2026 and has listed 26 victims, mostly in the US and UK. [Reported] ([Cyber Daily, Downies Collectables investigating dark web claims (2026.07)](https://www.cyberdaily.au/security/13945-exclusive-downies-collectables-investigating-darkweb-claims))
- Where we looked: Cyber Daily, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking externally exposed remote access and multi-factor authentication on admin accounts.
- **Exfiltration detection:** Set transfer volume anomaly alerts so that 500GB-scale external transfers do not go unnoticed for over two weeks.

## References

- Cyber Daily, Downies Collectables investigating dark web claims (2026.7.23): https://www.cyberdaily.au/security/13945-exclusive-downies-collectables-investigating-darkweb-claims
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
