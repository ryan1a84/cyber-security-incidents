# [Incident Record] Digital Agency GSS (file-sharing service, Japan)

> Summary: About 61,000 personal records of officials and contractors, and internal government files, possibly leaked. Files accessed by people outside the sharing list; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1120-JP-DIGITAL-AGENCY-GSS-FILESHARE |
| Target | Digital Agency GSS (file-sharing service, Japan) |
| Category | Overseas |
| Occurred | 7.30 |
| Disclosed | 11.20 |
| Type | Data breach |
| Damage | About 61,000 personal records of officials and contractors, and internal government files, possibly leaked |
| Cause | Files accessed by people outside the sharing list; method undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 7.30 to 11.12: Outsiders accessed shared files for about 3.5 months. It was detected on 11.12 and the service stopped. [Official]
- The first notice on 11.20 gave no count. On 12.28 the agency put it at about 61,000. [Reported]
- That is about 41,000 names, 15,000 phone numbers, 15,000 addresses and 5,000 emails. [Official]
- It is separate from the VPN breach disclosed in September (INC-2026-0911-JP-DIGITAL-AGENCY) and the Mynaportal case (INC-2026-1222-MYNAPORTAL-E-APPLICATION). [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([Digital Agency, GSS file-sharing leak follow-up (2026.12.28)](https://www.digital.go.jp/press/2d392f0d-68ee-4c04-af72-9902e8dad315))
- Where we looked: Digital Agency follow-up, PRSOL, an incident summary site.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check that share links expire and require recipient authentication.
- **Access logs:** Review access from outside the sharing list daily. Detection took 3.5 months here.

## References

- Digital Agency, GSS file-sharing leak follow-up (2026.12.28): https://www.digital.go.jp/press/2d392f0d-68ee-4c04-af72-9902e8dad315
- PRSOL, Digital Agency GSS 61,000-record leak analysis (2026.12.28): https://www.prsol.cc/2026/12/28/digital-agency-gss-61k-breach-followup-analysis/
- Jikenjiko Hukabori, 46 days from detection to count (2026.12.28): https://jikenjiko-hukabori.com/article/post-544423.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
