# [Incident Record] Companies using PTC Windchill and FlexPLM (Cl0p suspected, multiple countries)

> Summary: A group believed to be Cl0p mass-exploited an unauthenticated RCE vulnerability in the manufacturing PLM servers Windchill and FlexPLM.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0722-CLOP-PTC-WINDCHILL |
| Target | Companies using PTC Windchill and FlexPLM (Cl0p suspected, multiple countries) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.22 |
| Type | Data theft |
| Damage | Mass exploitation of PLM servers, campaign to steal design and product data |
| Cause | Exploitation of servers unpatched for a deserialization RCE (CVE-2026-12569) |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- ReliaQuest reported that an unauthenticated remote code execution vulnerability in PTC Windchill and FlexPLM (CVE-2026-12569, CVSS 9.3) was being actively exploited [Reported].
- As with MOVEit and Cleo, a group that appears to be Cl0p was assessed to be running a data theft campaign. The number and countries of victim organizations were not disclosed.
- PTC released a patch on June 17 and a warning about increased threat activity on June 26; CISA added it to KEV. Germany's BSI contacted customers directly.

## 2. Attack Techniques

- CVE-2026-12569 is an insecure deserialization vulnerability in Windchill and FlexPLM that allows remote code execution without authentication. [Reported] ([CyberInsider, Cl0p ransomware launches new large-scale data theft campaign (2026.07)](https://cyberinsider.com/cl0p-ransomware-launches-new-large-scale-data-theft-campaign/))
- PTC released a patch on June 17 and warned of increased threat activity on June 26. [Reported] ([CyberInsider, Cl0p ransomware launches new large-scale data theft campaign (2026.07)](https://cyberinsider.com/cl0p-ransomware-launches-new-large-scale-data-theft-campaign/))
- ReliaQuest reported active exploitation on July 22 and judged the method very similar to past Cl0p campaigns. [Reported] ([CyberInsider, Cl0p ransomware launches new large-scale data theft campaign (2026.07)](https://cyberinsider.com/cl0p-ransomware-launches-new-large-scale-data-theft-campaign/))
- CM Alliance summarized it as a Cl0p data theft attack targeting vulnerable systems. [Reported] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.08)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026))

## 3. Prevention Checkpoints

- **PLM servers:** Apply the Windchill/FlexPLM update (CS473270) immediately, and move them behind a VPN so they are not directly reachable from the internet.
- **Compromise check:** For servers exposed before patching, isolate them and preserve evidence, check for web shells and traces of bulk exfiltration, then return them to operation.

## References

- CyberInsider, Cl0p large-scale data theft campaign (2026.7.24): https://cyberinsider.com/cl0p-ransomware-launches-new-large-scale-data-theft-campaign/
- CM Alliance, Major Cyber Attacks July 2026: https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
