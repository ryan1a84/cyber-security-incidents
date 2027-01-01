# [Incident Record] Police legal database PNLD (UK)

> Summary: Contact details leaked from a legal DB used by police in England and Wales. The attacker claims 135,000 records.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0803-UK-PNLD |
| Target | Police legal database PNLD (UK) |
| Category | Overseas |
| Occurred | 7.26 |
| Disclosed | 8.3 |
| Type | Data leak |
| Damage | Names, affiliations and email addresses of police and justice workers leaked, about 135,000 records (claimed) |
| Cause | Leak and extortion after ExfilSquad intrusion, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- PNLD is a legal information service used for more than 30 years by the 43 police forces of England and Wales and the British Transport Police, and it also runs the public Q&A site Ask the Police [Reported].
- PNLD confirmed the breach and the publication of contact details, is investigating with the National Crime Agency (NCA), and reported to the ICO [Official].
- It said passwords and credentials, and information on victims, witnesses and suspects, were not affected [Official].

## 2. Attack Techniques

- The intrusion was detected on July 26 (Sunday). [Official] ([BleepingComputer, ExfilSquad leaks information of over 100,000 UK police (2026.8)](https://www.bleepingcomputer.com/news/security/exfilsquad-hackers-leak-info-of-over-100-000-uk-police-officers-staff/))
- The leaked items are names, affiliations and email addresses of police officers, staff, criminal justice workers and government partners, and names and email addresses of Ask the Police questioners. [Official] ([BleepingComputer, ExfilSquad leaks information of over 100,000 UK police (2026.8)](https://www.bleepingcomputer.com/news/security/exfilsquad-hackers-leak-info-of-over-100-000-uk-police-officers-staff/))
- ExfilSquad said it took about 135,000 records (114,000 subscribers, 21,000 questioners), 1.9GB, released a sample and demanded a ransom. [Claimed] ([BleepingComputer, ExfilSquad leaks information of over 100,000 UK police (2026.8)](https://www.bleepingcomputer.com/news/security/exfilsquad-hackers-leak-info-of-over-100-000-uk-police-officers-staff/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BleepingComputer (citing PNLD's statement), Privacy Guides and cm-alliance August roundups.

## 3. Prevention Checkpoints

- **Cause undisclosed:** For institutional subscription services, first check the web and admin paths that reach the subscriber DB and administrator accounts.
- **Reducing damage:** Since contact details of law enforcement workers were exposed, issue targeted phishing alerts right away.

## References

- BleepingComputer, ExfilSquad hackers leak info of over 100,000 UK police officers, staff (2026.8.3): https://www.bleepingcomputer.com/news/security/exfilsquad-hackers-leak-info-of-over-100-000-uk-police-officers-staff/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
