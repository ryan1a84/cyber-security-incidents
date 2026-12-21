# [Incident Record] Korea Hydro & Nuclear Power (한국수력원자력) (e-procurement web system)

> Summary: About 17,000 current and former employees' names, employee numbers and departments. Employee data queried through an authentication flaw in the e-procurement website.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1220-KHNP |
| Target | Korea Hydro & Nuclear Power (한국수력원자력) (e-procurement web system) |
| Category | Domestic |
| Occurred | 12.12 |
| Disclosed | 12.20 |
| Type | Web authentication flaw |
| Damage | About 17,000 current and former employees; name, employee number, department |
| Cause | Employee data queried through an authentication flaw in the e-procurement website |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-21 |

## 1. Incident Overview

- 12.12 around 08:43: An attacker queried employee data through an authentication flaw in the internet-facing e-procurement web system. [Reported]
- 12.17 around 19:50: The breach was found during an emergency security check requested by the government, more than five days after it happened. [Reported]
- KHNP blocked the attacking IP, shut the service down, reported to the authorities and notified affected employees individually. It is checking all of its external services. [Reported]
- It said vendor data, resident registration numbers, home addresses and core nuclear technology did not leak, and that plant control networks are physically separated closed networks and were not affected. [Reported]
- In the same week K-water (한국수자원공사) also confirmed a leak from internet services including e-procurement (INC-2026-1218-KWATER). No link between the two has been reported. [Inferred]

## 2. Attack Techniques

- The attacker used an authentication flaw in the e-procurement web system to query employee data. The flaw type and details were not disclosed. [Reported] ([Boannews (보안뉴스), KHNP system breach leaks data of 17,000 employees... e-procurement authentication flaw targeted (2026.12.20)](http://www.boannews.com/news/articleView.html?idxno=148117))
- Where we looked: Boannews report. KHNP's original statement and the names of the agencies it reported to were not obtained.

## 3. Prevention Checkpoints

- **E-procurement authentication:** Re-check authentication and permissions on the server for every lookup, and block requests for other people's data.
- **Detection:** Alert at once on bulk employee lookups through external web services. This one was found by an inspection more than five days later.

## References

- Boannews (보안뉴스), KHNP system breach leaks data of 17,000 employees... e-procurement authentication flaw targeted (2026.12.20): http://www.boannews.com/news/articleView.html?idxno=148117

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
