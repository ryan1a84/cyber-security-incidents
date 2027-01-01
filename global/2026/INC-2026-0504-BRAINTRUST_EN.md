# [Incident Record] Braintrust (브레인트러스트) (AI evaluation platform, US)

> Summary: Unauthorized access to an AWS account raised concerns that customer AI API keys were exposed; all customers asked to rotate keys. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0504-BRAINTRUST |
| Target | Braintrust (AI evaluation platform, US) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 5.4 |
| Type | Data leak |
| Damage | Concern that customer AI model API keys were exposed; all customers' keys rotated |
| Cause | Unauthorized access to an AWS cloud account; path under investigation |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- AI evaluation startup Braintrust announced unauthorized access to an AWS account via customer email on May 4 and a website notice on May 5 [Official]. This account stored the API keys customers use to call external AI models [Reported].

## 2. Attack Techniques

- Braintrust said it confirmed unauthorized access in one AWS account, locked the account, restricted access to related systems, and then rotated internal secrets. [Official] ([TechCrunch, AI evaluation startup Braintrust confirms breach, tells every customer to rotate sensitive keys (2026.05)](https://techcrunch.com/2026/05/06/ai-evaluation-startup-braintrust-confirms-breach-tells-every-customer-to-rotate-sensitive-keys/))
- One affected customer was confirmed, but all customers were asked to rotate their stored API keys. [Official] ([TechCrunch, AI evaluation startup Braintrust confirms breach, tells every customer to rotate sensitive keys (2026.05)](https://techcrunch.com/2026/05/06/ai-evaluation-startup-braintrust-confirms-breach-tells-every-customer-to-rotate-sensitive-keys/))
- A company spokesperson confirmed the incident but said there was no evidence of compromise so far, and that the cause was under investigation. [Reported] ([TechCrunch, AI evaluation startup Braintrust confirms breach, tells every customer to rotate sensitive keys (2026.05)](https://techcrunch.com/2026/05/06/ai-evaluation-startup-braintrust-confirms-breach-tells-every-customer-to-rotate-sensitive-keys/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: TechCrunch, CM Alliance May roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking access keys and admin permissions of cloud accounts holding customer secrets.
- **Customer key storage:** Encrypt customer API keys with KMS and receive alerts on key lookup and decryption calls.

## References

- TechCrunch, AI evaluation startup Braintrust confirms breach, tells every customer to rotate sensitive keys (2026.05.06): https://techcrunch.com/2026/05/06/ai-evaluation-startup-braintrust-confirms-breach-tells-every-customer-to-rotate-sensitive-keys/
- CM Alliance, Biggest Cyber Attacks, Data Breaches & Ransomware Attacks of May 2026 (2026.06): https://cm-alliance.com/cybersecurity-blog/biggest-cyber-attacks-data-breaches-ransomware-attacks-of-may-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
