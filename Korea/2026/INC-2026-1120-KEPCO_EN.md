# [Incident Record] KEPCO (한국전력)

> Summary: 1.52 million people, including resident registration numbers and bank accounts. External intrusion, path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1120-KEPCO |
| Target | KEPCO |
| Category | Domestic |
| Occurred | 11.19 |
| Disclosed | 11.20 |
| Type | Web service intrusion |
| Damage | 1.52 million people, including resident registration numbers and bank accounts |
| Cause | External intrusion, path under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- The path and method are being investigated by the National Intelligence Service (NIS) and the Ministry of Climate's cyber security center [Official].
- April–July 2026: An external assessment found 41 "critical" vulnerabilities (excluding duplicates); KEPCO said all were fixed before the incident [Reported].
- November 19: KEPCO learned of the e-procurement (SRM) leak from a dark web sales post and an English email from the hacker, and received and verified a sample. The hacker did not demand money [Reported].
- November 20: The KEPCO ON leak was noticed from abnormal access such as server overload [Reported].

### Downstream/chain impact and follow-up notices

- 10.4: KEPCO disclosed that, following an NIS notice on 10.1, the names, departments and phone numbers of about 24,000 employees had been posted on an external web page (a private cloud based in Hong Kong); on 10.23 about 11,000 retirees and vendor staff were added, bringing the total to 35,528 (for 400 current employees this included access-system facial recognition codes). The cause is under investigation, with hacking and a vendor leak both considered. [Reported]
- 11.19: An account named "Noiem" claimed on DarkForums to hold 592,585 KEPCO external user records, 48,697 internal user records, and supplier and bidding data; KEPCO received the hacker's email notifying it of the data theft the same day and confirmed the sample data on the 20th. [Reported]
- 12.23: KEPCO said the 11.19 leak held 466 military-related files, 6 of them non-public: five layout drawings of power receiving facilities and one electrical design drawing from a project with the Air Force. On 11.24 it had said the material was public. [Reported]

## 2. Attack Techniques

- On November 19, an attacker named "Noiem" posted a sales listing on a hacking forum. [Claimed] ([BleepingComputer, KEPCO confirms data breach impacting 1.5 million (2026.11)](https://www.bleepingcomputer.com/news/security/south-koreas-power-giant-kepco-confirms-data-breach-impacting-15-million/))
- The post claimed to hold 950,000 supplier records and even military and government procurement data. [Claimed] ([YTN, Post on overseas hacking site… hacker claims "KEPCO data leak" (2026.11.24)](https://www.ytn.co.kr/_ln/0102_202611241912016429))
- On November 23 a sales post offering records at 500 won each appeared on Telegram; the seller claimed the procurement system was the work of a separate team. [Claimed] ([CyberDelegate, KEPCO records listed on Telegram for 500 won each (2026.11)](https://www.cyberdelegate.com/kepco-data-breach-over-1-5-million-records-listed-on-telegram-for-500-won-each.md))
- KEPCO said only that the attack used advanced techniques such as AI. [Official] ([BleepingComputer, KEPCO confirms data breach impacting 1.5 million (2026.11)](https://www.bleepingcomputer.com/news/security/south-koreas-power-giant-kepco-confirms-data-breach-impacting-15-million/))
- KEPCO said a prior assessment found 2 "critical" vulnerabilities in the e-procurement system, which were fixed immediately. [Official] ([Bizhankook (비즈한국), KEPCO security assessment vulnerabilities (2026.11.27)](https://bizhankook.com/articles/kepco-data-breach-vulnerability.html))
- In October, contact details of 35,000 current, retired and vendor staff also leaked separately and were referred for investigation. [Reported] ([Reportera (리포테라), Data of 1.52 million citizens poured out (2026.11.23)](https://www.reportera.co.kr/news/kepco-personal-data-breach-1-5-million-accounts/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the externally exposed screens and account authentication of e-procurement (SRM) and KEPCO ON.
- **Sales post monitoring:** Continuously check whether company data appears in dark web and Telegram sales posts.

## References

- Byline Network (바이라인네트워크), KEPCO leak of 1.52 million (2026.11.22): https://byline.network/2026/11/22-629/
- YTN, KEPCO hacker email (2026.11.24): https://www.ytn.co.kr/_ln/0102_202611241912016429
- Bizhankook, KEPCO security assessment vulnerabilities (2026.11.27): https://bizhankook.com/articles/kepco-data-breach-vulnerability.html
- BleepingComputer, KEPCO confirms data breach impacting 1.5 million (2026.11): https://www.bleepingcomputer.com/news/security/south-koreas-power-giant-kepco-confirms-data-breach-impacting-15-million/
- CyberDelegate, KEPCO records listed on Telegram for 500 won each (2026.11): https://www.cyberdelegate.com/kepco-data-breach-over-1-5-million-records-listed-on-telegram-for-500-won-each.md
- Reportera, Data of 1.52 million citizens poured out (2026.11.23): https://www.reportera.co.kr/news/kepco-personal-data-breach-1-5-million-accounts/
- YTN, Personal data of all Korea Electric Power Corporation employees exposed externally (2026.10.4): https://www.ytn.co.kr/_ln/0102_202610042213417353
- Segye Ilbo (세계일보), KEPCO employee data found on Hong Kong server, external hacking suspected (2026.10.11): https://www.segye.com/newsView/20261011511992
- SBS Biz, KEPCO confirms 11,000 more people in personal data leak (2026.10.23): https://biz.sbs.co.kr/amp/article/20000341728
- Aju Business Daily (아주경제), KEPCO CEO Kim Dong-cheol apologizes for personal data leak (2026.10.19): https://ajunews.com/view/20261019111801292
- Dailysecu (데일리시큐), [Exclusive] Claim on dark web of "obtaining KEPCO personal data and bidding data"… possible link to e-procurement system SRM needs investigation (2026.11.20): https://www.dailysecu.com/news/articleView.html?idxno=209634
- Dailysecu, [Exclusive follow-up 2] PIPC opens investigation into KEPCO leak of 1.52 million people's data… KEPCO admits "received threatening email from hacker on the 19th" (2026.11.23): https://www.dailysecu.com/news/articleView.html?idxno=209678
- Weekly Hankook, KEPCO: six non-public military documents leaked in hack (2026.12.23): https://weekly.hankooki.com/news/articleView.html?idxno=7200422
- Green Economy News, KEPCO admits leak of non-public military data after 29 days (2026.12.24): https://greened.kr/news/articleView.html?idxno=358522

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
