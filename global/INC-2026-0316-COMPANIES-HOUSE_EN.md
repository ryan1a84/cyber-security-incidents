# [Incident Record] UK company registrar Companies House (UK)

> Summary: Any logged-in user could view and modify other companies' dashboards. Exposed for 5 months; whether it was exploited is under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0316-COMPANIES-HOUSE |
| Target | UK company registrar Companies House (UK) |
| Category | Overseas |
| Occurred | 2025.10 |
| Disclosed | 3.16 |
| Type | Vulnerability exposure |
| Damage | Dates of birth and addresses of officers of about 5 million companies could be viewed and changed |
| Cause | Missing permission check on WebFiling screen transitions |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The UK company registrar confirmed a flaw in its WebFiling service on March 16 and reported it to the ICO and NCSC [Official].
- The flaw, introduced during a system overhaul in October 2025, reportedly exposed information on about 5 million companies for about 5 months [Reported].
- Since actual exploitation has not been confirmed, the scale was lowered one level and recorded as 'Medium' [Inferred].

## 2. Attack Techniques

- A logged-in user could enter any company number in 'file on behalf of another company' and press 'back' on the authentication code screen to get into that company's dashboard. [Reported] ([BleepingComputer, UK's Companies House confirms security flaw exposed business data (2026.3)](https://www.bleepingcomputer.com/news/security/uks-companies-house-confirms-security-flaw-exposed-business-data/))
- Non-public officer dates of birth, home addresses and company emails were visible, and some information of other companies could be changed without authorization. [Official] ([BleepingComputer, UK's Companies House confirms security flaw exposed business data (2026.3)](https://www.bleepingcomputer.com/news/security/uks-companies-house-confirms-security-flaw-exposed-business-data/))
- An external reporter found it; the agency took the service down on March 13 and fixed and restored it on the 16th. [Reported] ([BleepingComputer, UK's Companies House confirms security flaw exposed business data (2026.3)](https://www.bleepingcomputer.com/news/security/uks-companies-house-confirms-security-flaw-exposed-business-data/))

## 3. Prevention Checkpoints

- **Server-side permission checks:** Regardless of screen flow (such as going back), have the server verify the permission relationship between the user and the target company on every request.
- **Post-overhaul checks:** After a system overhaul, make testing that includes permission bypass (IDOR) scenarios a deployment condition.
- **Reporting channel:** Publish a vulnerability reporting channel and response deadlines so external reports don't arrive late.

## References

- BleepingComputer, UK's Companies House confirms security flaw exposed business data (2026.3.16): https://www.bleepingcomputer.com/news/security/uks-companies-house-confirms-security-flaw-exposed-business-data/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
