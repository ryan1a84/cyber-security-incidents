# [Incident Record] City of La Ciotat website (local government, France)

> Summary: City home page defaced, data theft being checked. Website break-in, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-LA-CIOTAT |
| Target | City of La Ciotat website (local government, France) |
| Category | Overseas |
| Occurred | around 12.25 |
| Disclosed | 12.25 |
| Type | Web defacement |
| Damage | City home page defaced, data theft being checked |
| Cause | Website break-in, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Around Christmas the home page of La Ciotat in southern France was replaced with a Christmas greeting. The site was back at 9:25 a.m. on Dec 26. [Reported]
- The city said the site had probably been hit by a cyberattack and told residents not to open emails sent under the attacker's name. It has not confirmed any data theft. [Reported]
- The attacker claims to have taken more than 11 GB. FrenchBreaches, which reviewed the file list, reported 824 file names pointing to ID cards, passports or residence permits, plus parking permit requests. [Claimed]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Clubic, La Ciotat demande à ses habitants de ne pas ouvrir les e-mails du pirate présumé de son site, qui dit avoir volé 11 Go de données (2026.12)](https://www.clubic.com/actualite-645799-la-ciotat-cyberattaque-mairie-email-kezuraa-ne-pas-ouvrir.html))
- Where we looked: Clubic (quoting the city). ICI and CNews articles could not be opened.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, limit website admin access to the internal network and review plugins and admin accounts.
- **Move ID copies:** Do not leave ID copies from online requests on the web server; move them to separate storage and delete them once processed.

## References

- Clubic, La Ciotat demande à ses habitants de ne pas ouvrir les e-mails du pirate présumé de son site, qui dit avoir volé 11 Go de données (2026.12.26): https://www.clubic.com/actualite-645799-la-ciotat-cyberattaque-mairie-email-kezuraa-ne-pas-ouvrir.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
