# [Incident Record] Foxconn (Hon Hai Precision, Taiwan)

> Summary: Some servers breached; theft of recruitment and vendor/partner data claimed. Exploitation of a server security vulnerability suspected; details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-FOXCONN-WHITEARMOR |
| Target | Foxconn (Hon Hai Precision, Taiwan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.2 |
| Type | Data leak |
| Damage | Some servers breached; theft of recruitment and vendor/partner data claimed |
| Cause | Exploitation of a server security vulnerability suspected; details undisclosed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Foxconn confirmed a breach of some system servers in a December 2 regulatory filing [Official].
- Extortion group WhiteArmor claimed to have stolen 55GB and demanded USD 15 million [Claimed]. This is a separate case from the May North American plant incident.

## 2. Attack Techniques

- In the December 2 filing, it said it secured the breached servers and patched the related security vulnerability, with no impact on operations or finances. [Official] ([SecurityWeek, Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt (2026.12)](https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/))
- It did not disclose which vulnerability or whether data was taken. [Reported] ([SecurityWeek, Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt (2026.12)](https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/))
- WhiteArmor posted on its leak site on November 29, claiming over 200,000 job applicant records, over 20,000 vendor/partner records and over 236,000 factory access records, and demanded USD 15 million in bitcoin. [Claimed] ([SecurityWeek, Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt (2026.12)](https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/))
- SecurityWeek said the samples appear to be real employee and recruitment data but could not independently confirm the theft. [Reported] ([SecurityWeek, Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt (2026.12)](https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/))

## 3. Prevention Checkpoints

- **Vulnerable servers:** Regularly check the patch status of externally exposed servers and set deadlines for emergency patches. (based on inferred path)
- **Recruitment/access data:** Set retention limits on job applicant and factory access records and detect bulk exfiltration.

## References

- SecurityWeek, Foxconn Confirms Server Hack Amid $15 Million Extortion Attempt (2026.12.3): https://www.securityweek.com/foxconn-confirms-server-hack-amid-15-million-extortion-attempt/
- Privacy Guides, Data Breach Roundup (Nov 27 - Dec 3, 2026) (2026.12.4): https://www.privacyguides.org/news/2026/12/04/data-breach-roundup-nov-27-dec-3-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
