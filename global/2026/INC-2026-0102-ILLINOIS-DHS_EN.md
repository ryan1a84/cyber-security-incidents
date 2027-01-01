# [Incident Record] Illinois Department of Human Services IDHS (USA)

> Summary: Data of about 700,000 benefit recipients public on a mapping service for up to 4 years. Public-setting error.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0102-ILLINOIS-DHS |
| Target | Illinois Department of Human Services IDHS (USA) |
| Category | Overseas |
| Occurred | 2021.4 |
| Disclosed | 1.2 |
| Type | Data exposure |
| Damage | Data of about 700,000 recipients publicly exposed (up to 4 years) |
| Cause | Internal map uploaded to a mapping site with public settings |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Maps that the Illinois Department of Human Services (IDHS) made for internal planning were uploaded to a mapping site with incorrect public settings, exposing data of about 700,000 people, including Medicaid recipients, externally from 2021 to 2025 [Official]. It said it could not determine who viewed them.

## 2. Attack Techniques

- Maps that staff made for planning office locations and resource allocation were externally viewable because of incorrect privacy settings. [Official] ([NPR Illinois, Health care data breach affects 600,000 patients, Illinois agency says (2026.1)](https://www.nprillinois.org/illinois/2026-01-06/health-care-data-breach-affects-600-000-patients-illinois-agency-says))
- They included 672,616 Medicaid and MSP recipients (addresses, case numbers, demographics; names excluded) and 32,401 rehabilitation service users (names, addresses, case numbers, referral sources). [Reported] ([BleepingComputer, Illinois Department of Human Services data breach affects 700K people (2026.1)](https://www.bleepingcomputer.com/news/security/illinois-department-of-human-services-data-breach-affects-700k-people/amp/))
- It was discovered on September 22, 2025 and restricted to internal staff only by September 26; the mapping site could not identify viewers. [Reported] ([BleepingComputer, Illinois Department of Human Services data breach affects 700K people (2026.1)](https://www.bleepingcomputer.com/news/security/illinois-department-of-human-services-data-breach-affects-700k-people/amp/))
- Afterwards, identifiable customer data was blocked from being uploaded to public mapping platforms. [Official] ([NPR Illinois, Health care data breach affects 600,000 patients, Illinois agency says (2026.1)](https://www.nprillinois.org/illinois/2026-01-06/health-care-data-breach-affects-600-000-patients-illinois-agency-says))

## 3. Prevention Checkpoints

- **External SaaS sharing settings:** Periodically review the visibility of material uploaded to external services such as maps, documents and BI.
- **Upload control:** Set DLP rules so that files containing personal data are not uploaded to public platforms.
- **View logs:** Do not keep personal data on services that do not log views.

## References

- BleepingComputer, Illinois Department of Human Services data breach affects 700K people (2026.1): https://www.bleepingcomputer.com/news/security/illinois-department-of-human-services-data-breach-affects-700k-people/amp/
- NPR Illinois, Health care data breach affects 600,000 patients, Illinois agency says (2026.1): https://www.nprillinois.org/illinois/2026-01-06/health-care-data-breach-affects-600-000-patients-illinois-agency-says

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
