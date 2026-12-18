# [Incident Record] Inha University (인하대학교) (Academic Information System, main website)

> Summary: Members' student IDs, contact numbers, emails and addresses; website down for 14 hours. Intrusion by ransomware group Gunra, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0105-INHA-UNIV |
| Target | Inha University (Academic Information System, main website) |
| Category | Domestic |
| Occurred | 2025.12.28 |
| Disclosed | 1.5 |
| Type | Ransomware (Gunra) |
| Damage | Members' student IDs, contact numbers, emails and addresses; website down for 14 hours |
| Cause | Intrusion by ransomware group Gunra, intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 2025.12.28: A ransomware attack around 6:50 a.m. caused an outage of the main website that lasted about 14 hours; it was restored around 9 p.m. [Reported]
- 2025.12.29: Reports said the university had reported the breach to KISA and possible leakage to the PIPC, and that Gunra claimed on the dark web to have stolen 650GB of internal data, posting samples containing names, resident registration numbers, grades, etc. [Claimed]
- 1.5: The university posted a notice on its website that some personal data contained in the system appeared to have been leaked, and filed a complaint with the Korean National Police Agency against Gunra for violating the Information and Communications Network Act. [Official]
- 1.8: It informed members by email that student IDs, mobile numbers, landline numbers, emails and addresses were leaked, and said leakage of names had not been confirmed. The scale is under police investigation, and it reported to the Ministry of Education, KISA and the PIPC. [Official]
- 8.11: A report on a joint Korea–US Gunra advisory said the university believes names, contact details and emails of about 10,000 members were stolen (Gunra also claims about 10,000). [Reported]

## 2. Attack Techniques

- It was reported that Gunra hacked the Academic Information System and then proposed negotiations to the university by email. [Reported] ([Boannews (보안뉴스), Ransomware group 'Gunra' claims theft of 650GB of Inha University internal data (2025.12.30)](http://www.boannews.com/news/articleView.html?idxno=141228))
- Gunra uses double extortion, encrypting systems and then threatening to publish data exfiltrated beforehand; it was first spotted in Korea in April 2025. [Reported] ([Boannews, Ransomware group 'Gunra' claims theft of 650GB of Inha University internal data (2025.12.30)](http://www.boannews.com/news/articleView.html?idxno=141228))
- According to the joint Korea–US advisory (FBI analysis), Gunra mainly intrudes through vulnerabilities in internet-exposed devices such as firewalls and VPNs, but Inha University's intrusion path has not been disclosed. [Reported] ([Segye Ilbo (세계일보), Demanding money with hacked data as hostage… advisory on international ransomware 'Gunra' (2026.8.11)](https://www.segye.com/newsView/20260811519831))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Electronic Times 2025.12.29; Boannews 2025.12.30; Twig 1.5; Kyeongin Ilbo 1.9; Segye Ilbo 8.11 Gunra advisory

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the patch status of externally exposed devices such as firewalls and VPNs, which Gunra mainly targets, and multi-factor authentication on remote access accounts (based on inferred path).
- **Cause undisclosed:** Detect bulk queries and external transfers from the Academic Information System DB, and keep separate offline backups to shorten recovery time if encrypted.

## References

- Electronic Times (전자신문), Ransomware group claims hacking of internal data of Inha University, 'down for 14 hours'… "650GB in size" (2025.12.29): https://m.etnews.com/20251229000427
- Boannews, Ransomware group 'Gunra' claims theft of 650GB of Inha University internal data (2025.12.30): http://www.boannews.com/news/articleView.html?idxno=141228
- Twig (트윅), Signs of personal data leak… Inha University sues hacker group 'Gunra' (2026.1.5): https://www.twig24.com/news/2026/01/05/20260105500166
- Kyeongin Ilbo (경인일보), Inha University members' personal data stolen… student IDs, mobile numbers, addresses leaked (2026.1.9): https://www.kyeongin.com/article/1757501
- Segye Ilbo, Demanding money with hacked data as hostage… advisory on international ransomware 'Gunra' (2026.8.11): https://www.segye.com/newsView/20260811519831

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
