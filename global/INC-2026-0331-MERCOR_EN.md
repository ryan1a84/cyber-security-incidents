# [Incident Record] Mercor (AI Recruiting and Data Labeling, USA)

> Summary: AI data company confirmed downstream/chain impact from the tampered LiteLLM package. Lapsus$ claimed to have published internal data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0331-MERCOR |
| Target | Mercor (AI Recruiting and Data Labeling, USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.31 |
| Type | Supply chain |
| Damage | Security incident confirmed; Lapsus$ claimed to publish Slack and ticket data |
| Cause | Breach via the LiteLLM supply chain attack |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Mercor, an AI talent and data company valued at USD 10 billion, confirmed on March 31 a security incident linked to the LiteLLM supply chain attack [Official].
- The company described itself as "one of thousands of companies" affected by the LiteLLM compromise [Official].
- The second breach in late November is recorded separately (INC-2026-1215-MERCOR-2).

## 2. Attack Techniques

- The malware planted in the LiteLLM package was linked to TeamPCP and was removed within a few hours. [Reported] ([TechCrunch, Mercor says it was hit by cyberattack tied to compromise of open source LiteLLM project (2026.3)](https://techcrunch.com/2026/03/31/mercor-says-it-was-hit-by-cyberattack-tied-to-compromise-of-open-source-litellm-project/))
- Lapsus$ claimed the attack on its leak site, and samples TechCrunch saw included Slack data, ticket data and videos of conversations between AI and contractors. [Claimed] ([TechCrunch, Mercor says it was hit by cyberattack tied to compromise of open source LiteLLM project (2026.3)](https://techcrunch.com/2026/03/31/mercor-says-it-was-hit-by-cyberattack-tied-to-compromise-of-open-source-litellm-project/))
- The company did not answer whether it is related to the Lapsus$ claim or whether customer and contractor data was accessed. [Reported] ([TechCrunch, Mercor says it was hit by cyberattack tied to compromise of open source LiteLLM project (2026.3)](https://techcrunch.com/2026/03/31/mercor-says-it-was-hit-by-cyberattack-tied-to-compromise-of-open-source-litellm-project/))

## 3. Prevention Checkpoints

- **Open source dependencies:** Install AI libraries too only at hash-pinned versions, and adopt new versions after verification.
- **Secret rotation:** Rotate all cloud keys and Slack and ticket system tokens in environments where the tampered package ran.

## References

- TechCrunch, Mercor says it was hit by cyberattack tied to compromise of open source LiteLLM project (2026.3.31): https://techcrunch.com/2026/03/31/mercor-says-it-was-hit-by-cyberattack-tied-to-compromise-of-open-source-litellm-project/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
