# [Incident Record] Several Czech towns (via a municipal police and parking system vendor, Czech Republic)

> Summary: 5 of 10 customer cities attacked; web servers and parking systems down. Unpatched Microsoft flaw exploited on systems from the same vendor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-CZECH-MUNICIPAL-PARKING-VENDOR |
| Target | Several Czech towns (via a municipal police and parking system vendor, Czech Republic) |
| Category | Overseas |
| Occurred | mid-December |
| Disclosed | 12.22 |
| Type | Service outage |
| Damage | 5 of 10 customer cities attacked; web servers and parking systems down |
| Cause | Unpatched Microsoft flaw exploited on systems from the same vendor |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Several Czech towns took web servers offline after a series of attacks. Municipal services such as parking were disrupted, and the towns were not named. [Reported]
- Five of the 10 cities using one supplier of municipal police and parking software were attacked. The supplier said personal and technical data on some servers may have been compromised. [Reported]
- The servers were secured in consultation with the national cyber agency NÚKIB, which advised faster patching and less exposure. [Reported]

## 2. Attack Techniques

- The attackers targeted a vulnerability in Microsoft software. [Reported] ([Anadolu Agency, Cyberattacks disrupt municipal services in several Czech towns (2026.12)](https://aa.com.tr/en/europe/cyberattacks-disrupt-municipal-services-in-several-czech-towns/4167235))
- It was reported only as an unpatched flaw, and no CVE number was given. [Reported] ([NationPress, Cyberattacks knock Czech city servers offline (2026.12)](https://www.nationpress.com/all/cyberattacks-knock-czech-city-servers-offline))
- Where we looked: Anadolu Agency, NationPress. The Radio Prague International original could not be opened.

## 3. Prevention Checkpoints

- **Vendor patch duty:** Write into the contract who patches Microsoft components on vendor servers and by when, with a separate deadline for emergency fixes.
- **Reduce exposure:** Expose only the needed pages of parking and enforcement web servers and keep the rest behind a VPN.
- **Check all customers:** When one city is hit, isolate and check every other city running the same product at once.

## References

- Anadolu Agency, Cyberattacks disrupt municipal services in several Czech towns (2026.12.22): https://aa.com.tr/en/europe/cyberattacks-disrupt-municipal-services-in-several-czech-towns/4167235
- NationPress, Cyberattacks knock Czech city servers offline (2026.12.23): https://www.nationpress.com/all/cyberattacks-knock-czech-city-servers-offline

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
