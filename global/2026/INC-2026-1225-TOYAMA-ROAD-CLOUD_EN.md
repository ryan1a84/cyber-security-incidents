# [Incident Record] Toyama Prefecture (road maintenance cloud, via NiX JAPAN, Japan)

> Summary: 1,006 records of staff and road workers: names, emails, affiliations, passwords. Unauthorized access to the vendor's system; path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-TOYAMA-ROAD-CLOUD |
| Target | Toyama Prefecture (road maintenance cloud, via NiX JAPAN, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.25 |
| Type | Supply chain |
| Damage | 1,006 records of staff and road workers: names, emails, affiliations, passwords |
| Cause | Unauthorized access to the vendor's system; path under investigation |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.25: The prefecture disclosed it and stopped the service. Duplicates mean fewer actual people. [Official]
- No misuse is confirmed. The date of the breach was not given. [Official]
- 12.28: Three public works offices of Nara Prefecture said login IDs, names, emails and affiliations of 252 staff leaked through the same vendor. [Official]

## 2. Attack Techniques

- The breached system belongs to the vendor NiX JAPAN. The method and flaw type are undisclosed. [Official] ([Toyama Prefecture, announcement on the road maintenance cloud leak (2026.12.25)](https://www.pref.toyama.jp/1501/hodo/20261225_izikannrishisutemu_jyouhourouei.html))
- Where we looked: Toyama Prefecture announcement.

## 3. Prevention Checkpoints

- **Work cloud services:** Ask how the vendor stores passwords and change any reused ones.

## References

- Toyama Prefecture, announcement on the road maintenance cloud leak (2026.12.25): https://www.pref.toyama.jp/1501/hodo/20261225_izikannrishisutemu_jyouhourouei.html
- Nara Prefecture, Road maintenance cloud data leak (2026.12.28): https://www.pref.nara.lg.jp/n136/p133092.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
