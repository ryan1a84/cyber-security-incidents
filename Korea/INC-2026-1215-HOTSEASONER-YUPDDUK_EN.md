# [Incident Record] Hot Seasoner (핫시즈너) (Dongdaemun Yupdduk franchisor web server)

> Summary: Member resident numbers, account numbers and passwords may have leaked; scale undisclosed. Malicious files uploaded through an IIS web server flaw.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-HOTSEASONER-YUPDDUK |
| Target | Hot Seasoner (핫시즈너) (Dongdaemun Yupdduk franchisor web server) |
| Category | Domestic |
| Occurred | 12.10 |
| Disclosed | 12.15 |
| Type | Web service intrusion |
| Damage | Member resident numbers, account numbers and passwords may have leaked; scale undisclosed |
| Cause | Malicious files uploaded through an IIS web server flaw |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.10 to 12.12: The web server saw abnormal access and odd file uploads. [Reported]
- It was reported to KISA on 12.15. A possible leak was confirmed on 12.23 and reported in the press on 12.29. [Reported]
- Names, IDs, emails, phone numbers, IPs and cash receipt data are also included. Some fields are encrypted. [Reported]

## 2. Attack Techniques

- The company believes an IIS web server flaw was used. Details are under investigation. [Reported] ([Naeoe Economic TV, possible Yupdduk data leak (2026.12.29)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029895))
- Attacks on NemesIIS (CVE-2026-142748), a .NET Framework flaw that hits IIS servers, spread in December. Whether it is the same flaw is undisclosed. [Inferred]
- Where we looked: Naeoe Economic TV, Boannews.

## 3. Prevention Checkpoints

- **IIS servers:** Check the December IIS emergency patch and look for unknown files in upload folders.
- **Resident numbers:** Ask why a restaurant member database holds them, then delete them.

## References

- Naeoe Economic TV, possible Yupdduk data leak (2026.12.29): https://www.nbntv.co.kr/news/articleView.html?idxno=4029895
- Boannews, file upload attack on Yupdduk web server (2026.12.29): https://www.boannews.com/news/articleView.html?idxno=148325

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
