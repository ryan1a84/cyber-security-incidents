# [Incident Record] HMRC (UK tax authority, customer contact records)

> Summary: 8.5 million records of names, addresses and contact history. WebLogic flaw (CVE-2017-10271) left unpatched despite a warning.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-HMRC-WEBLOGIC |
| Target | HMRC (UK tax authority, customer contact records) |
| Category | Overseas |
| Occurred | 2023.9.1~10.25 |
| Disclosed | 12.18 |
| Type | Data leak |
| Damage | 8.5 million records of names, addresses and contact history |
| Cause | WebLogic flaw (CVE-2017-10271) left unpatched despite a warning |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- In late 2023 an outsider accessed 8.5 million customer contact records in a legacy data centre. It first became public on 2026.12.18 with the data protection regulator's formal reprimand. [Official]
- The data were names, addresses and contact dates; HMRC says tax accounts were not accessed. [Official]
- HMRC did not notice it itself; the NCSC alerted it in January 2024. It has decided not to notify the people affected. [Reported]

## 2. Attack Techniques

- Attackers exploited CVE-2017-10271, an Oracle WebLogic flaw disclosed in 2017. [Reported] ([The Next Web, HMRC denies cover-up after hackers took 8.5 million people's records (2026.12)](https://thenextweb.com/news/hmrc-hack-8-5-million-records-unpatched-flaw-jenrick-cover-up))
- An outside party warned about the vulnerable server in March 2023, but HMRC accepted the risk because it planned to leave the data centre. [Reported] ([The Next Web, HMRC denies cover-up after hackers took 8.5 million people's records (2026.12)](https://thenextweb.com/news/hmrc-hack-8-5-million-records-unpatched-flaw-jenrick-cover-up))
- Data were taken on several occasions from 2023.9.1 to 10.25. [Reported] ([The Next Web, HMRC denies cover-up after hackers took 8.5 million people's records (2026.12)](https://thenextweb.com/news/hmrc-hack-8-5-million-records-unpatched-flaw-jenrick-cover-up))
- Where we looked: HMRC response, The Next Web.

## 3. Prevention Checkpoints

- **Retire legacy systems:** Do not defer patches because a move is planned; while the system remains, cut external access and keep it in scope for scanning.
- **Patch exposed systems:** Patch known flaws on internet-facing servers within days, or block access if you cannot.
- **Notification rule:** Set a rule to notify people directly about multi-million-record leaks even when the risk is rated low.

## References

- HMRC, HMRC's response to the Information Commission report on a 2023 data incident (2026.12.18): https://www.gov.uk/government/publications/hmrcs-response-to-the-information-commission-report/hmrcs-response-to-the-information-commission-report-on-a-2023-data-incident
- The Next Web, HMRC denies cover-up after hackers took 8.5 million people's records (2026.12.22): https://thenextweb.com/news/hmrc-hack-8-5-million-records-unpatched-flaw-jenrick-cover-up

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
