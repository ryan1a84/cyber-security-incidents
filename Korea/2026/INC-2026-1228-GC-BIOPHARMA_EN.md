# [Incident Record] GC Biopharma (GC녹십자) (pharma, internal business documents)

> Summary: Some internal business documents confirmed leaked; no personal data leak confirmed. External cyberattack; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-GC-BIOPHARMA |
| Target | GC Biopharma (GC녹십자) (pharma, internal business documents) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.28 |
| Type | Internal system breach |
| Damage | Some internal business documents confirmed leaked; no personal data leak confirmed |
| Cause | External cyberattack; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.28: The ransomware group INC Ransom listed the company on its leak site. [Reported]
- The group claims 1.72 TB and about 2.39 million files. [Claimed]
- The company confirmed that some ordinary documents leaked. It has not confirmed any leak of core manufacturing technology or personal data. [Reported]

## 2. Attack Techniques

- The company said only that it fixed a vulnerable segment. The method is undisclosed. [Reported] ([Boan News, INC Ransom claims 1.72 TB from GC Biopharma (2026.12.28)](https://www.boannews.com/news/articleView.html?idxno=148270))
- Whether any systems were encrypted is not reported. [Reported] ([Daily Secu, GC Biopharma confirms internal documents leaked (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210552))
- Where we looked: Boan News, Daily Secu.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start with exposed VPNs, file servers and unpatched devices.
- **R&D and process files:** Keep regulatory and process files apart from shared folders and alert on bulk transfers.

## References

- Boan News, INC Ransom claims 1.72 TB from GC Biopharma (2026.12.28): https://www.boannews.com/news/articleView.html?idxno=148270
- Daily Secu, GC Biopharma confirms internal documents leaked (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210552

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
