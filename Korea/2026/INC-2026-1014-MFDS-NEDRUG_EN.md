# [Incident Record] Ministry of Food and Drug Safety (식품의약품안전처) and Korea Institute of Drug Safety & Risk Management (한국의약품안전관리원) (Drug Safety Nara (의약품안전나라))

> Summary: 1,195 clinical trial reporting staff's names, mobile numbers and emails. Unauthenticated download of non-public clinical trial documents because the backend did not verify view permissions.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1014-MFDS-NEDRUG |
| Target | Ministry of Food and Drug Safety and Korea Institute of Drug Safety & Risk Management (Drug Safety Nara) |
| Category | Domestic |
| Occurred | 10.12 |
| Disclosed | 10.14 |
| Type | Web vulnerability (missing authorization check) |
| Damage | 1,195 clinical trial reporting staff's names, mobile numbers and emails |
| Cause | Unauthenticated download of non-public clinical trial documents because the backend did not verify view permissions |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.12: Around midnight, clinical trial information on the Drug Safety Nara website was leaked through abnormal access. The MFDS said it became aware the same day and blocked system access early on 10.13. [Official]
- 10.13: At the National Assembly audit, lawmaker Lee So-hee (이소희) said she had downloaded 2,672 non-public clinical trial result documents without login or authentication using a simple script made with ChatGPT. [Reported]
- 10.14: A notice of the leak and an apology were posted on Drug Safety Nara, disclosing the leak of 1,195 reporting staff's names, mobile numbers and emails, and the incident was reported to the PIPC. [Official]
- 10.14: The ministry said it had strengthened validation functions, removed unnecessary lookup fields, and carried out additional vulnerability checks and fixes on the website. [Official]

## 2. Attack Techniques

- Clinical trial information on the website was leaked through abnormal access; as follow-up, validation functions in the system were strengthened and unnecessary lookup fields removed. [Official] ([Drug Safety Nara, Notice of personal data leak on Drug Safety Nara and apology (2026.10.14)](https://nedrug.mfds.go.kr/bbs/23/1151))
- The public-facing screen blocked lookups as 'under maintenance', but the backend server did not verify login or view permissions, so non-public documents could be downloaded without authentication. [Reported] ([Dailypharm (데일리팜), MFDS's 'opaque administration' leads to leak of 1,195 people's personal data (2026.10.16)](https://dailypharm.com/user/news/343467))
- 2,672 non-public documents were downloaded with a simple download script made with ChatGPT; 2,208 of them contained clinical trial staff's personal mobile numbers without de-identification. [Reported] ([Dailypharm, 'Drug Safety Nara' breached at audit… MFDS apologizes for personal data leak (2026.10.15)](https://www.dailypharm.com/user/news/343462))

## 3. Prevention Checkpoints

- **Drug Safety Nara document lookup/download API:** Verify login, per-document public status and view permission on the server for every request, not by blocking the screen.
- **Detection:** Apply rate limits and alerts to consecutive document downloads from a single IP or session, to catch scripted collection immediately.
- **Reduce damage:** De-identify staff personal contact details in clinical trial reports before posting, or split them into a separate field so they are not downloaded with the documents.

## References

- Drug Safety Nara, Notice of personal data leak on Drug Safety Nara and apology (2026.10.14): https://nedrug.mfds.go.kr/bbs/23/1151
- Dailypharm, 'Drug Safety Nara' breached at audit… MFDS apologizes for personal data leak (2026.10.15): https://www.dailypharm.com/user/news/343462
- Dailypharm, MFDS's 'opaque administration' leads to leak of 1,195 people's personal data (2026.10.16): https://dailypharm.com/user/news/343467

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
