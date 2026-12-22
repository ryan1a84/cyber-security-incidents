# [Incident Record] Hange (Chocotto Land, etc., Japan)

> Summary: 62,000 hashed passwords etc.; service shut down. Unauthorized server access, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1103-HANGE |
| Target | Hange (Chocotto Land, etc., Japan) |
| Category | Overseas Game Company |
| Occurred | 11.3 |
| Disclosed | 11.3 |
| Type | - |
| Damage | 62,000 hashed passwords etc.; service shut down |
| Cause | Unauthorized server access, path undisclosed |
| Impact Scale | - |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Large member DBs: Capcom 11.77 million records; Hange suffered damage severe enough that it gave up on recovery and ended its service early [Official]. Neither disclosed the intrusion path.

## 2. Attack Techniques

- On November 3 it detected possible unauthorized external access, ran emergency maintenance at 23:00 and blocked the communication path. [Official] ([SmartScope, Summary of Hange unauthorized access (per ENSAPIA Tokyo 4th report) (2026.11)](https://smartscope.blog/blog/hange-personal-information-leaked-via-unauthorized-access-ensapia-2026/))
- On November 4 it said there were no traces of ID/password leakage, but on November 13 it confirmed hashed passwords had leaked. [Official] ([SmartScope, Summary of Hange unauthorized access (per ENSAPIA Tokyo 4th report) (2026.11)](https://smartscope.blog/blog/hange-personal-information-leaked-via-unauthorized-access-ensapia-2026/))
- The intrusion path and password hashing method have not been disclosed; an external security firm is investigating. [Reported] ([issoh tech blog, Summary of Hange unauthorized access (2026.11.30)](https://www.issoh.co.jp/tech/details/19731/))
- On October 22 it stopped the avatar image server in response to a PHP vulnerability, but any link to the breach is undisclosed. [Reported] ([issoh tech blog, Summary of Hange unauthorized access (2026.11.30)](https://www.issoh.co.jp/tech/details/19731/))
- Saying security hardening was difficult on its aging systems, it chose to rebuild on a new platform instead of resuming. [Official] ([Famitsu, Hange service ends early (2026.11.30)](https://www.famitsu.com/article/202611/95591))
- 2,961 partial masked card numbers and 6 security codes were also leaked. [Official] ([issoh tech blog, Summary of Hange unauthorized access (2026.11.30)](https://www.issoh.co.jp/tech/details/19731/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the PHP versions of aging web servers and externally exposed servers.
- **Card information:** Never store card security codes under any circumstances.

## References

- Famitsu, Hange service ends early (2026.11.30): https://www.famitsu.com/article/202611/95591
- SmartScope, Summary of Hange unauthorized access (per ENSAPIA Tokyo 4th report) (2026.11): https://smartscope.blog/blog/hange-personal-information-leaked-via-unauthorized-access-ensapia-2026/
- issoh tech blog, Summary of Hange unauthorized access (2026.11.30): https://www.issoh.co.jp/tech/details/19731/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
