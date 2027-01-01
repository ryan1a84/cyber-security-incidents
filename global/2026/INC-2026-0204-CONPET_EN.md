# [Incident Record] Conpet (Romania)

> Summary: Internal IT and website outage; oil transport operations normal. Ransomware (Qilin), intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0204-CONPET |
| Target | Conpet (Romania) |
| Category | Overseas |
| Occurred | 2.3 |
| Disclosed | 2.4 |
| Type | Ransomware |
| Damage | Internal IT and website outage; oil transport operations normal |
| Cause | Ransomware (Qilin), intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Romanian state pipeline operator Conpet announced that its internal IT and website were knocked out by a cyberattack [Official]. SCADA and telecommunications systems were unaffected so crude oil transport was normal; Qilin claimed to have stolen about 1TB and posted samples including passport copies [Claimed].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- In a Wednesday (2.4) press release, the company said its internal IT infrastructure and website were attacked and operational technology (SCADA and telecommunications systems) was unaffected. [Official] ([BleepingComputer, Romanian oil pipeline operator Conpet discloses cyberattack (2026.2)](https://www.bleepingcomputer.com/news/security/romanian-oil-pipeline-operator-conpet-discloses-cyberattack-qilin-ransomware/))
- It is recovering with the national cybersecurity authority, reported to the Directorate for Investigating Organized Crime and Terrorism (DIICOT) and filed a criminal complaint. [Official] ([BleepingComputer, Romanian oil pipeline operator Conpet discloses cyberattack (2026.2)](https://www.bleepingcomputer.com/news/security/romanian-oil-pipeline-operator-conpet-discloses-cyberattack-qilin-ransomware/))
- Qilin listed Conpet on its leak site, claiming to have taken about 1TB of documents, and published financial data and a dozen or so photos of passport copies. [Claimed] ([BleepingComputer, Romanian oil pipeline operator Conpet discloses cyberattack (2026.2)](https://www.bleepingcomputer.com/news/security/romanian-oil-pipeline-operator-conpet-discloses-cyberattack-qilin-ransomware/))
- Where we looked: BleepingComputer report (citing Conpet press release), CM-Alliance February roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Recheck network segmentation to confirm that paths from internal IT to OT (SCADA) are actually cut.
- **Data exfiltration:** Separately monitor bulk exfiltration from document stores that hold ID documents such as passport copies.

## References

- BleepingComputer, Romanian oil pipeline operator Conpet discloses cyberattack (2026.2): https://www.bleepingcomputer.com/news/security/romanian-oil-pipeline-operator-conpet-discloses-cyberattack-qilin-ransomware/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
