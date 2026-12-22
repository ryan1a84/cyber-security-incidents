# [Incident Record] ISU System (이수시스템) (Recruitment Application Solution)

> Summary: Client companies' applicants' names, dates of birth, resident registration numbers, etc. (inferred). Attack on a recruitment solution vulnerability (detailed path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-ISU-SYSTEM-RECRUIT |
| Target | ISU System (Recruitment Application Solution) |
| Category | Domestic |
| Occurred | 11.27 |
| Disclosed | 12.10 |
| Type | External hacking (path undisclosed) |
| Damage | Client companies' applicants' names, dates of birth, resident registration numbers, etc. (inferred) |
| Cause | Attack on a recruitment solution vulnerability (detailed path undisclosed) |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.27: At around 5:51 a.m., the recruitment solution operated by ISU System on an outsourced basis was hit by an external hacking attack. [Reported]
- 11.28: After 7 p.m., the recruitment services of HMM, Hyundai Corporation (현대코퍼레이션), Hyundai Nevis (현대네비스) and EcoPro (에코프로) were suspended. [Reported]
- 12.1: At around 5:20 p.m., the company became aware of the incident and reported to the PIPC and KISA. [Reported]
- 12.10: It was reported that a leak of some personal information contained in the file names of application attachments was confirmed, and that the items presumed leaked are name, date of birth, resident registration number and phone number. The total scale is undisclosed. [Reported]

### Downstream/Chain Impact and Follow-up Notices

- 12.10: Client company EcoPro also temporarily suspended its recruitment site from the evening of 11.28 and redirected EcoPro HN production-job applications to a separate inquiry channel. [Reported]

## 2. Attack Techniques

- An external attacker attacked the recruitment solution, and the company said it blocked the intrusion path and the attacker's access and urgently remediated the vulnerability. The specific vulnerability type was not disclosed. [Reported] ([CEO Score Daily (CEO스코어데일리), [Exclusive] Large-company job applicants' personal information pours out… EcoPro 'suspends' recruitment service (2026.12.10)](https://ceoscoredaily.com/page/view/2026120909050915633))
- It took about four days from the attack (early 11.27) to detection (afternoon of 12.1). [Reported] ([CEO Score Daily, [Exclusive] Large-company job applicants' personal information pours out… EcoPro 'suspends' recruitment service (2026.12.10)](https://ceoscoredaily.com/page/view/2026120909050915633))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: CEO Score Daily report; ISU System and client company notices (not found in search)

## 3. Prevention Checkpoints

- **Cause undisclosed:** For outsourced systems such as recruitment solutions that gather applicant files from many client companies in one place, review upload and attachment handling paths first, and client companies should require submission of vulnerability assessment results in outsourcing contracts.
- **Outsourced processors and clients:** Since it took four days from attack to detection, set alerts for anomalies such as bulk viewing or downloading of attachments, and rename files at upload so that personal information such as resident registration numbers does not end up in file names.

## References

- CEO Score Daily, [Exclusive] Large-company job applicants' personal information pours out… EcoPro 'suspends' recruitment service (2026.12.10): https://ceoscoredaily.com/page/view/2026120909050915633

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
