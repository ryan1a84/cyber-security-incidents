# [Incident Record] Telus Digital (Canada)

> Summary: Breach of some systems at a BPO firm confirmed. ShinyHunters claims 1PB exfiltrated, 28 client companies affected, and a USD 65 million demand.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0312-TELUS-DIGITAL |
| Target | Telus Digital (Canada) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.12 |
| Type | Data leak |
| Damage | Breach of some systems confirmed; mass exfiltration of BPO client data claimed |
| Cause | Reuse of GCP credentials found in earlier leaked data (claimed) |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Canadian call center outsourcing (BPO) firm Telus Digital confirmed "unauthorized access to some systems" on March 12 [Official].
- ShinyHunters claimed it exfiltrated nearly 1PB over several months, including data of 28 client companies, and demanded USD 65 million [Claimed].
- The company did not disclose what was leaked. Since the scale is an attacker claim, impact scale was recorded one level lower as 'Medium' [Inferred]. In the same month there was a claim that Crunchyroll was breached via this company's agent account [Claimed].

## 2. Attack Techniques

- The company confirmed unauthorized access to some systems, said it is investigating with a forensics firm and law enforcement, and that operations are normal. [Official] ([BleepingComputer, Telus Digital confirms breach after hacker claims 1 petabyte data theft (2026.3)](https://www.bleepingcomputer.com/news/security/telus-digital-confirms-breach-after-hacker-claims-1-petabyte-data-theft/))
- The attacker claimed initial entry using Google Cloud Platform credentials found in data leaked in the Salesloft Drift incident (2025). [Claimed] ([BleepingComputer, Telus Digital confirms breach after hacker claims 1 petabyte data theft (2026.3)](https://www.bleepingcomputer.com/news/security/telus-digital-confirms-breach-after-hacker-claims-1-petabyte-data-theft/))
- It further claimed it scanned the exfiltrated data with TruffleHog to find other credentials and reached a large BigQuery instance. [Claimed] ([BleepingComputer, Telus Digital confirms breach after hacker claims 1 petabyte data theft (2026.3)](https://www.bleepingcomputer.com/news/security/telus-digital-confirms-breach-after-hacker-claims-1-petabyte-data-theft/))
- The claimed exfiltrated data includes support records, call recordings, agent evaluations, source code, FBI background check results, and Salesforce data. [Claimed] ([BleepingComputer, Telus Digital confirms breach after hacker claims 1 petabyte data theft (2026.3)](https://www.bleepingcomputer.com/news/security/telus-digital-confirms-breach-after-hacker-claims-1-petabyte-data-theft/))

## 3. Prevention Checkpoints

- **Rotating leaked credentials:** After a partner SaaS incident, find, revoke, and replace all cloud keys and tokens that were left in that SaaS (based on inferred path).
- **Secret exposure:** Regularly scan for keys embedded in repositories, tickets, and shared documents to find them before attackers do.
- **Client data separation:** In environments handling multiple clients' data, like BPO, separate accounts and storage per client so one breach does not spread.

## References

- BleepingComputer, Telus Digital confirms breach after hacker claims 1 petabyte data theft (2026.3.12): https://www.bleepingcomputer.com/news/security/telus-digital-confirms-breach-after-hacker-claims-1-petabyte-data-theft/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
