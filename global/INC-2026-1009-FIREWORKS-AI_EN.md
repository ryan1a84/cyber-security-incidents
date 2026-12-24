# [Incident Record] Via Fireworks AI (Uber, Notion, Cursor, etc.) (USA)

> Summary: About 150,000 Uber drivers (license information and images), Notion AI chat transcripts. After stealing an AI inference provider's internal credentials, the attacker accessed customer data. Data promised zero retention also leaked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1009-FIREWORKS-AI |
| Target | Via Fireworks AI (Uber, Notion, Cursor, etc.) (USA) |
| Category | Overseas |
| Occurred | 8.3–10.7 (1st), 10.23–10.30 (2nd) |
| Disclosed | 10.9 |
| Type | Supply chain |
| Damage | About 150,000 Uber drivers (license information and images), Notion AI chat transcripts |
| Cause | After stealing an AI inference provider's internal credentials, the attacker accessed customer data. Data promised zero retention also leaked |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- AI inference provider Fireworks AI issued a security notice on October 9 and later said two breaches led to access to customers' secrets, datasets and billing information [Official].
- Customer Uber confirmed a leak of driver license information, and Notion confirmed a leak of some users' AI chat transcripts [Reported]. According to the Texas filing, 149,346 people were affected at Uber [Reported].
- Knock-on damage: COVER (hololive operator, Japan) announced on 12.23 a possible leak of 784 pieces of business text (12 about customers) entered into Notion AI from 10.5 to 10.24. [Official]

## 2. Attack Techniques

- The first incident (8.3–10.7) involved abusing the platform with stolen Fireworks credentials and a service vulnerability. [Official] ([Fireworks AI, October 2026 security incident update (2026.10)](https://fireworks.ai/security/bulletins/october-2026-security-incident-update))
- In the second incident, a third-party cloud provider hosting R&D machines was breached on October 23, reaching development machines and part of the production systems. [Official] ([Fireworks AI, October 2026 security incident update (2026.10)](https://fireworks.ai/security/bulletins/october-2026-security-incident-update))
- The attacker took API keys and tokens stored in environment variables of evaluation jobs in some customer accounts, and Fireworks linked it to LLM resale (LLMJacking) by a financially motivated group. [Official] ([Fireworks AI, October 2026 security incident update (2026.10)](https://fireworks.ai/security/bulletins/october-2026-security-incident-update))
- Uber said it was notified on October 9 that the provider's internal credentials had been stolen and Uber data accessed. [Official] ([TechCrunch, Uber confirms hackers stole thousands of drivers' license information in data breach (2026.11)](https://techcrunch.com/2026/11/13/uber-confirms-hackers-stole-thousands-of-drivers-license-information-in-data-breach/))
- Notion data was contractually under zero data retention (ZDR) but remained in the provider's environment and was exfiltrated. [Reported] ([Panorays, Uber Data Breach via Fireworks AI (2026.11)](https://panorays.com/blog/uber-data-breach/))
- For Cursor, keys exposed in this incident led to a fake Claude Code extension being posted on its extension marketplace. [Reported] ([IANS, Notion chat transcripts, Uber drivers' data exposed in Fireworks AI breach (2026.11)](https://www.ians.com/news/notion-chat-transcripts-uber-drivers-data-exposed-in-fireworks-ai-breach))

## 3. Prevention Checkpoints

- **AI vendor data:** Verify whether data sent to inference providers is actually retained through audits, not just the contract.
- **Vendor keys:** Narrow the scope of API keys entrusted to vendors, and have a procedure to rotate them all immediately upon notice of a vendor incident.
- **Chain check:** Prepare in advance a list of services using the same vendor so the scope of impact can be identified quickly.

## References

- Fireworks AI, October 2026 security incident update (2026.10–11): https://fireworks.ai/security/bulletins/october-2026-security-incident-update
- TechCrunch, Uber confirms hackers stole thousands of drivers' license information in data breach (2026.11.13): https://techcrunch.com/2026/11/13/uber-confirms-hackers-stole-thousands-of-drivers-license-information-in-data-breach/
- IANS, Notion chat transcripts, Uber drivers' data exposed in Fireworks AI breach (2026.11): https://www.ians.com/news/notion-chat-transcripts-uber-drivers-data-exposed-in-fireworks-ai-breach
- Panorays, Uber Data Breach via Fireworks AI (2026.11): https://panorays.com/blog/uber-data-breach/
- COVER notice (2026.12.23): https://cover-corp.com/news/detail/c2026122301

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
