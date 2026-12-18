# [Incident Record] Instructure (Canvas LMS, US)

> Summary: Names, emails and messages of students, faculty and staff at thousands of educational institutions leaked. Vulnerability in the free teacher account environment exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0501-INSTRUCTURE-CANVAS |
| Target | Instructure (Canvas LMS, US) |
| Category | Overseas |
| Occurred | 4.29 (detected), 5.7 second attack |
| Disclosed | 5.1 |
| Type | Data leak |
| Damage | Names, emails and messages of students, faculty and staff, thousands of educational institutions |
| Cause | Exploitation of a support ticket vulnerability in the free teacher account environment |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Instructure, which operates the educational LMS Canvas, disclosed unauthorized access on May 1 [Official]. ShinyHunters put its name to it and began extortion, and after a second attack on May 7 Canvas was put into maintenance mode [Official]. It is a chain incident in which universities and schools in multiple countries were harmed together via a single SaaS [Inferred].

## 2. Attack Techniques

- On April 29 it detected unauthorized activity in Canvas, cut off access and called in an external forensics firm. [Official] ([Instructure, Security Incident Update (2026.05~09)](https://www.instructure.com/incident_update))
- The attacker used a Free-For-Teacher account, and a support ticket-related vulnerability in this environment was exploited. [Official] ([Instructure, Security Incident Update (2026.05~09)](https://www.instructure.com/incident_update))
- Free-For-Teacher accounts could be created without institutional verification and ran on the same operational infrastructure as paying customers. [Reported] ([Bitdefender, Technical Advisory: ShinyHunters Breach of Instructure Canvas LMS (2026.05)](https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-shinyhunters-breach-instructure-canvas-lms))
- On May 7 the attacker attempted further access via a second vulnerability, but it was detected and blocked within about 10 minutes, and the company said there was no additional leak. [Official] ([Instructure, Security Incident Update (2026.05~09)](https://www.instructure.com/incident_update))
- The leaked items are usernames, emails, course names, enrollment information and messages; it said learning content, assignments and credentials were not included. [Official] ([Instructure, Security Incident Update (2026.05~09)](https://www.instructure.com/incident_update))
- The attacker claimed data on 275 million people from about 9,000 schools, but the company did not confirm this. [Claimed] ([Bitdefender, Technical Advisory: ShinyHunters Breach of Instructure Canvas LMS (2026.05)](https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-shinyhunters-breach-instructure-canvas-lms))
- It said that on May 11 it reached an agreement with the attacker, got the data back and received deletion logs. [Official] ([Instructure, Security Incident Update (2026.05~09)](https://www.instructure.com/incident_update))

## 3. Prevention Checkpoints

- **Free/trial tenants:** Separate accounts created without identity verification from the paying customers' production environment.
- **Support ticket function:** Check cross-tenant authorization on ticket attachment and lookup APIs.
- **Bulk query detection:** Set a threshold that immediately blocks a single account reading data from multiple institutions.

## References

- Instructure, Security Incident Update (2026.05~09): https://www.instructure.com/incident_update
- Bitdefender, Technical Advisory: ShinyHunters Breach of Instructure Canvas LMS (2026.05): https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-shinyhunters-breach-instructure-canvas-lms
- Privacy Guides, Data Breach Roundup (May 1 - May 7, 2026) (2026.05.11): https://www.privacyguides.org/news/2026/05/11/data-breach-roundup-may-1-may-7-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
