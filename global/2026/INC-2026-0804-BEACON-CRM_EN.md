# [Incident Record] UK charities via Beacon CRM (UK)

> Summary: Copy of customer DB of about 1,500 charities believed exfiltrated. AWS access key exposed in public JS build artifacts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0804-BEACON-CRM |
| Target | UK charities via Beacon CRM (UK) |
| Category | Overseas |
| Occurred | 7.27 |
| Disclosed | 8.4 |
| Type | Supply chain |
| Damage | Copy of customer DB of about 1,500 charities believed exfiltrated |
| Cause | AWS access key exposed in public JS build artifacts |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Beacon, a UK CRM SaaS for charities, disclosed a breach on August 4 [Official]. A copy of the DB with all customer data (including attachments) appears to have been created and downloaded in readable form, and the company could not determine the scope of impact among its 1,500-plus clients [Official].

## 2. Attack Techniques

- Malicious activity occurred for 1 hour 27 minutes in the early hours of July 27, and AWS cost reports showed a spike in data transfer on the 27th–28th. [Official] ([The Register, AWS key exposed in JavaScript may have lit way to Beacon's charity data (2026.08)](https://www.theregister.com/security/2026/08/13/aws-key-exposed-in-javascript-may-have-lit-way-to-beacons-charity-data/5287303))
- The company considered an AWS access key that 'may have been exposed in public JavaScript build artifacts' the most likely cause. [Official] ([The Register, AWS key exposed in JavaScript may have lit way to Beacon's charity data (2026.08)](https://www.theregister.com/security/2026/08/13/aws-key-exposed-in-javascript-may-have-lit-way-to-beacons-charity-data/5287303))
- Stored data was encrypted, but it appears it could be pulled out decrypted with the stolen key's permissions; the company said there was no persistence mechanism inside AWS. [Official] ([The Register, AWS key exposed in JavaScript may have lit way to Beacon's charity data (2026.08)](https://www.theregister.com/security/2026/08/13/aws-key-exposed-in-javascript-may-have-lit-way-to-beacons-charity-data/5287303))
- The Molly Rose Foundation, English National Ballet, Sheffield Hospitals Charity and others announced they were affected, and serious incident reports to the Charity Commission followed. [Reported] ([The Register, AWS key exposed in JavaScript may have lit way to Beacon's charity data (2026.08)](https://www.theregister.com/security/2026/08/13/aws-key-exposed-in-javascript-may-have-lit-way-to-beacons-charity-data/5287303))

## 3. Prevention Checkpoints

- **Build pipeline:** Run secret scanning before deployment so cloud keys do not end up in frontend bundles, and use only temporary credentials on the client.
- **Key permissions:** Remove DB snapshot and full export permissions from app keys, and set cost and log alerts on bulk transfers and snapshot creation.
- **Clients:** Reduce attachments and sensitive items kept in the CRM, and define response procedures for outsourced processor incidents.

## References

- The Register, AWS key exposed in JavaScript may have lit way to Beacon's charity data (2026.08.13): https://www.theregister.com/security/2026/08/13/aws-key-exposed-in-javascript-may-have-lit-way-to-beacons-charity-data/5287303

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
