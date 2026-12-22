# [Incident Record] Armed Forces Medical Command (mobile medical imaging system PACS)

> Summary: Abnormal access to about 8GB (1,000+ images) of medical images from 6 military hospitals. A communication port that should have been closed was open externally, allowing access to mobile PACS.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0724-AFMC-PACS |
| Target | Armed Forces Medical Command (국군의무사령부) (mobile medical imaging system PACS) |
| Category | Domestic |
| Occurred | 2025.11–12 |
| Disclosed | 7.24 |
| Type | Unauthorized access via externally exposed port |
| Damage | Abnormal access to about 8GB (1,000+ images) of medical images from 6 military hospitals |
| Cause | A communication port that should have been closed was open externally, allowing access to mobile PACS |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 2025.11–12: IPs from several foreign countries made unauthorized connections to mobile PACS and abnormally accessed about 8GB of data (1,000+ medical images). The port was reachable from outside from November 2025 to March 2026. [Reported]
- April: The breach was confirmed in a central security audit of the Medical Command by the Defense Counterintelligence Command, and the military stopped operating mobile PACS. [Reported]
- 7.24: Disclosed through the office of Rep. Lim Jong-deuk (임종득) of the National Assembly Defense Committee and military authorities. Six military hospitals (Goyang, Yangju, Pocheon, Gangneung, Guri, Daegu) were affected; data included sex, age, treatment dates and X-rays, and whether anything was actually viewed or downloaded has not been confirmed. [Reported]

## 2. Attack Techniques

- A communication port that should have been closed for security was open externally, and mobile PACS was accessed through it. [Reported] ([Dailymedi (데일리메디), Signs of hacking of medical data at 6 military hospitals… abnormal access (2026.7.24)](https://www.dailymedi.com/news/news_view.php?wr_id=938721))
- The connections came from multiple foreign IPs. [Reported] ([Dailymedi, Signs of hacking of medical data at 6 military hospitals… abnormal access (2026.7.24)](https://www.dailymedi.com/news/news_view.php?wr_id=938721))
- The breach was discovered in an April 2026 central security audit by the Defense Counterintelligence Command. [Reported] ([Dailymedi, Signs of hacking of medical data at 6 military hospitals… abnormal access (2026.7.24)](https://www.dailymedi.com/news/news_view.php?wr_id=938721))

## 3. Prevention Checkpoints

- **Block exposed ports:** Remove direct external exposure of medical imaging systems and allow access only through authenticated paths such as VPN.
- **Early detection:** Set real-time alerts on foreign IP connections and bulk image queries, and run regular external exposure checks more often than the audit cycle.
- **Damage reduction:** Keep only the minimum data needed for viewing on mobile PACS, and log image views/downloads so the leak scope can be determined.

## References

- Dailymedi, Signs of hacking of medical data at 6 military hospitals… abnormal access (2026.7.24): https://www.dailymedi.com/news/news_view.php?wr_id=938721

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
