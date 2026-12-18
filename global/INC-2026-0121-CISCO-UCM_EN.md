# [Incident Record] Cisco Unified CM Zero-Day CVE-2026-20045 (Multiple Countries)

> Summary: Unauthenticated remote code execution zero-day in voice communications management servers; exploitation attempts confirmed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0121-CISCO-UCM |
| Target | Cisco Unified CM Zero-Day CVE-2026-20045 (Multiple Countries) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.21 |
| Type | Mass-exploited vulnerability |
| Damage | Risk of root takeover of communications management servers (affected organizations undisclosed) |
| Cause | Insufficient input validation in the web management interface (zero-day) |
| Impact Scale | Small |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On January 21, Cisco fixed a remote code execution vulnerability (CVE-2026-20045) in the web management interface of voice communications products such as Unified CM and said it had confirmed actual exploitation attempts [Official]. Affected organizations were not disclosed.

## 2. Attack Techniques

- Due to insufficient input validation of HTTP requests to the web management interface, OS commands can be executed with crafted requests alone, without authentication. [Official] ([Cisco, Security advisory cisco-sa-voice-rce-mORhqY4b (CVE-2026-20045) (2026.1)](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b))
- Because an attacker can escalate to root after gaining regular user privileges, it was rated 'Critical' despite a CVSS of 8.2. [Official] ([Cisco, Security advisory cisco-sa-voice-rce-mORhqY4b (CVE-2026-20045) (2026.1)](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b))
- Affected products are Unified CM, SME, IM&P, Unity Connection and Webex Calling Dedicated Instance, and there are no workarounds. [Official] ([Cisco, Security advisory cisco-sa-voice-rce-mORhqY4b (CVE-2026-20045) (2026.1)](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b))
- Cisco PSIRT confirmed actual exploitation attempts. [Official] ([Cisco, Security advisory cisco-sa-voice-rce-mORhqY4b (CVE-2026-20045) (2026.1)](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b))

## 3. Prevention Checkpoints

- **Admin interface exposure:** Separate the UCM web management interface from the internet and user networks and open it only on the management network.
- **Emergency patching:** Apply 14SU5, 15SU4 or version-specific patches immediately (move 12.5 to a newer version).
- **Detection:** Look for abnormal requests with Snort rules (65750–65752) and web logs.

## References

- Cisco, Security advisory cisco-sa-voice-rce-mORhqY4b (CVE-2026-20045) (2026.1): https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-voice-rce-mORhqY4b

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
