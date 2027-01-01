# [Incident Record] Upbound Group (Upbound / Acima, US)

> Summary: After customer information and documents were stolen from a rental/lease company, Acima lease fraud caused losses of about USD 13 million. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0722-UPBOUND-ACIMA |
| Target | Upbound Group (Upbound / Acima, US) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.22 |
| Type | Data leak / financial fraud |
| Damage | About USD 13 million in fraudulent leases using stolen information |
| Cause | Theft of customer information and documents; intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Upbound Group, formerly Rent-A-Center, said in an SEC filing that customer information and documents taken in a cyber breach were used for lease fraud [Official].
- The Acima segment had losses of about USD 13 million in Q2. This is a case where stolen information led directly to financial loss.

## 2. Attack Techniques

- The company disclosed that "certain non-sensitive customer information and other documents" were taken without authorization. [Official] ([BleepingComputer, Upbound says hack caused $13 million in fraudulent Acima leases (2026.07)](https://bleepingcomputer.com/news/security/upbound-says-hack-caused-13-million-in-fraudulent-acima-leases))
- The attackers used this information to enter fake lease contracts in Acima's systems and take goods; Acima paid the retailers, but no lease payments came in. [Official] ([BleepingComputer, Upbound says hack caused $13 million in fraudulent Acima leases (2026.07)](https://bleepingcomputer.com/news/security/upbound-says-hack-caused-13-million-in-fraudulent-acima-leases))
- The number of affected customers, the intrusion method and the detection date were not disclosed. [Reported] ([BleepingComputer, Upbound says hack caused $13 million in fraudulent Acima leases (2026.07)](https://bleepingcomputer.com/news/security/upbound-says-hack-caused-13-million-in-fraudulent-acima-leases))
- Where we looked: BleepingComputer, CM-Alliance July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review accounts and external paths that reach systems storing customer identity documents.
- **Lease screening:** Assuming identity documents have leaked, detect as a group new contracts concentrated on the same documents or contact details.

## References

- BleepingComputer, Upbound says hack caused $13 million in fraudulent Acima leases (2026.7.22): https://bleepingcomputer.com/news/security/upbound-says-hack-caused-13-million-in-fraudulent-acima-leases
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
