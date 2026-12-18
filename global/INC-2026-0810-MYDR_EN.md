# [Incident Record] MyDr (electronic medical records platform, Poland)

> Summary: PESEL, medical and prescription information of about 18.8 million people leaked. Claimed XXE remote code execution followed by GitHub key and AWS access.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0810-MYDR |
| Target | MyDr (electronic medical records platform, Poland) |
| Category | Overseas |
| Occurred | Before 8.6 |
| Disclosed | 8.10 |
| Type | Data leak |
| Damage | PESEL, medical and prescription information of about 18.8 million people leaked |
| Cause | Claimed XXE remote code execution followed by GitHub key and AWS access |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Information on about half of Poland's population (about 18.8 million people) was taken from MyDr EDM, an electronic medical records platform used by 12,000 medical institutions [Official]. The Minister of Digital Affairs confirmed it, and the Central Cybercrime Bureau opened an investigation [Official].

## 2. Attack Techniques

- Security outlet Zaufana Trzecia Strona first reported it on August 10, and the Ministry of Digital Affairs issued a notice on the 12th. [Reported] ([Notes from Poland, Poland hit by theft of 19 million patients' data from medical platform (2026.08)](https://notesfrompoland.com/2026/08/13/poland-hit-by-theft-of-19-million-patients-data-from-medical-platform/))
- Authorities said that by August 6 at the latest, an unknown person had gained unauthorized access to MyDr's IT systems via the internet. [Official] ([GovInfoSecurity, Hack on Med Software Firm Hits Half of Poland's Population (2026.08)](https://www.govinfosecurity.com/hack-on-med-software-firm-hits-half-polands-population-a-32580))
- The attacker claimed to have achieved remote code execution via an XXE vulnerability in PKCS#12 certificate processing, obtained source code with a GitHub API key, and then reached AWS infrastructure; ZTS said it partly verified this. [Claimed] ([GovInfoSecurity, Hack on Med Software Firm Hits Half of Poland's Population (2026.08)](https://www.govinfosecurity.com/hack-on-med-software-firm-hits-half-polands-population-a-32580))
- The leaked items, about 2.5TB, include PESEL (national ID-level number), names, contacts, medical records and prescription information; the company said it was too early to pinpoint the cause. [Reported] ([GovInfoSecurity, Hack on Med Software Firm Hits Half of Poland's Population (2026.08)](https://www.govinfosecurity.com/hack-on-med-software-firm-hits-half-polands-population-a-32580))

## 3. Prevention Checkpoints

- **File parsers:** Disable external entities (XXE) in certificate and XML upload processing and run upload functions in a separate isolated environment. (based on inferred path)
- **Development keys:** Remove long-lived GitHub and AWS keys left on app servers and repositories, and enforce short-lived credentials and MFA.
- **Limiting damage:** Encrypt national ID-level identifiers separately from medical data and detect bulk lookups.

## References

- Notes from Poland, Poland hit by theft of 19 million patients' data from medical platform (2026.08.13): https://notesfrompoland.com/2026/08/13/poland-hit-by-theft-of-19-million-patients-data-from-medical-platform/
- GovInfoSecurity, Hack on Med Software Firm Hits Half of Poland's Population (2026.08.17): https://www.govinfosecurity.com/hack-on-med-software-firm-hits-half-polands-population-a-32580

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
