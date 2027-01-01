# [Incident Record] Novo Nordisk (Denmark)

> Summary: Pseudonymized clinical trial patient data and healthcare professional contact details leaked; some systems shut down. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0611-NOVO-NORDISK |
| Target | Novo Nordisk (Denmark) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 6.11 |
| Type | Data leak |
| Damage | Pseudonymized clinical trial patient data and healthcare professional contact details; some systems shut down |
| Cause | Unauthorized access to internal IT systems, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Clinical trial data was copied out of internal systems at Novo Nordisk, maker of Wegovy and Ozempic [Official].
- The company took some internal systems down but said core business was operating normally [Official].
- FulcrumSec claimed it demanded USD 25 million, but the company did not comply [Claimed].

## 2. Attack Techniques

- On June 11, the company said some clinical trial patient data had been copied out without authorization from internal IT systems. [Official] ([The Star (Reuters), Novo Nordisk flags patient data breach from some clinical trials in cyberattack (2026.6)](https://www.thestar.com.my/tech/tech-news/2026/06/11/novo-nordisk-hit-by-cyber-incident-probes-data-breach))
- The patient data is pseudonymized information such as patient ID, birth year, gender, biomarkers, health and immunogenicity data. [Official] ([SecurityAffairs, Novo Nordisk confirms data theft: what attackers took and what they didn't (2026.6)](https://securityaffairs.com/193650/security/novo-nordisk-confirms-data-theft-what-attackers-took-and-what-they-didnt.html))
- Healthcare professional data was not pseudonymized and includes name, license number, email, phone, WhatsApp and workplace. [Official] ([BleepingComputer, Pharmaceutical giant Novo Nordisk discloses security breach (2026.6)](https://bleepingcomputer.com/news/security/pharmaceutical-giant-novo-nordisk-discloses-security-breach))
- Some internal systems were taken offline and are being restored in stages. [Official] ([SecurityAffairs, Novo Nordisk confirms data theft: what attackers took and what they didn't (2026.6)](https://securityaffairs.com/193650/security/novo-nordisk-confirms-data-theft-what-attackers-took-and-what-they-didnt.html))
- On June 16, FulcrumSec claimed it stole more than 1TB and demanded USD 25 million, which was refused. It also said it had been inside for more than two months. [Claimed] ([The Star (Reuters), Hacking group claims major hack of Novo Nordisk and attempted $25 million extortion (2026.6)](https://www.thestar.com.my/tech/tech-news/2026/06/17/hacking-group-claims-major-hack-of-novo-nordisk-and-attempted-25-million-extortion))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Novo Nordisk announcement (citing Reuters), BleepingComputer, SecurityAffairs, cm-alliance June 2026 incident roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking exfiltration controls that block bulk copying out of clinical data repositories.
- **Long dwell time:** Given the claim of a two-month dwell, re-sweep the history of abnormal long-term access by internal accounts.

## References

- The Star (Reuters), Novo Nordisk flags patient data breach from some clinical trials in cyberattack (2026.6.11): https://www.thestar.com.my/tech/tech-news/2026/06/11/novo-nordisk-hit-by-cyber-incident-probes-data-breach
- BleepingComputer, Pharmaceutical giant Novo Nordisk discloses security breach (2026.6.12): https://bleepingcomputer.com/news/security/pharmaceutical-giant-novo-nordisk-discloses-security-breach
- SecurityAffairs, Novo Nordisk confirms data theft: what attackers took and what they didn't (2026.6.15): https://securityaffairs.com/193650/security/novo-nordisk-confirms-data-theft-what-attackers-took-and-what-they-didnt.html
- The Star (Reuters), Hacking group claims major hack of Novo Nordisk and attempted $25 million extortion (2026.6.17): https://www.thestar.com.my/tech/tech-news/2026/06/17/hacking-group-claims-major-hack-of-novo-nordisk-and-attempted-25-million-extortion

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
