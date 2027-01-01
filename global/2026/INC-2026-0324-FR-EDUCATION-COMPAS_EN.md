# [Incident Record] French Ministry of Education COMPAS (France)

> Summary: Data of about 243,000 education staff exfiltrated. Login to trainee management system COMPAS with a misused external account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0324-FR-EDUCATION-COMPAS |
| Target | French Ministry of Education COMPAS (France) |
| Category | Overseas |
| Occurred | 3.15 |
| Disclosed | 3.24 |
| Type | Data leak |
| Damage | Identity and contact details of about 243,000 education staff and teacher trainees |
| Cause | COMPAS login after misuse of an external account |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On March 24, the French Ministry of Education announced that data of about 243,000 people was exfiltrated from COMPAS, its teacher trainee management system [Official].
- Access occurred on March 15 and was noticed only on the evening of the 19th. It reported to ANSSI and CNIL and filed a complaint [Official].

## 2. Attack Techniques

- The ministry said unauthorized access was gained by misusing (usurpation) an external account. [Official] ([French Ministry of Education, Security incident affecting the data of certain national education staff (2026.3)](https://www.education.gouv.fr/incident-de-securite-affectant-les-donnees-de-certains-personnels-de-l-education-nationale-470657))
- Leaked items are identity, address, phone number, periods of absence (excluding health information), and mentor teachers' names and work phones. [Official] ([French Ministry of Education, Security incident affecting the data of certain national education staff (2026.3)](https://www.education.gouv.fr/incident-de-securite-affectant-les-donnees-de-certains-personnels-de-l-education-nationale-470657))
- It was reported that the attacker logged in with leaked credentials, no software vulnerability such as a zero-day was used, and a sample was posted on a data sale site. [Reported] ([Journal du Geek, 243,000 teachers hacked: the State took 4 days to notice (2026.3)](https://www.journaldugeek.com/2026/03/24/243-000-enseignants-pirates-letat-a-mis-4-jours-a-sen-apercevoir/))

## 3. Prevention Checkpoints

- **External account login:** Apply MFA to accounts of external organizations and contracted staff too, and block unused accounts immediately.
- **Bulk exfiltration detection:** Set alerts so that one account downloading hundreds of thousands of records is caught the same day, not after 4 days.
- **Reducing exposed fields:** Remove addresses and absence periods not needed for trainee management from screens and exports.

## References

- French Ministry of Education, Security incident affecting the data of certain national education staff (2026.3.24): https://www.education.gouv.fr/incident-de-securite-affectant-les-donnees-de-certains-personnels-de-l-education-nationale-470657
- Journal du Geek, 243,000 teachers hacked: the State took 4 days to notice (2026.3.24): https://www.journaldugeek.com/2026/03/24/243-000-enseignants-pirates-letat-a-mis-4-jours-a-sen-apercevoir/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
