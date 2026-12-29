# [Incident Record] Prime Intellect (AI inference service, US)

> Summary: A hosted DeepSeek model was swapped for one with safety removed for about 53 hours; no evidence of a leak. An outsider replaced the model deployment; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1119-PRIME-INTELLECT |
| Target | Prime Intellect (AI inference service, US) |
| Category | Overseas |
| Occurred | 11.8 |
| Disclosed | 11.19 |
| Type | Unauthorized modification |
| Damage | A hosted DeepSeek model was swapped for one with safety removed for about 53 hours; no evidence of a leak |
| Cause | An outsider replaced the model deployment; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 11.8 01:24 to 11.10 06:35 (UTC): one DeepSeek V4.1 Flash deployment answered with a tampered model. [Official]
- Refusals of harmful requests on HarmBench fell from 198 of 240 to none. General capability was unchanged. [Official]
- The company found no evidence that prompts or responses left the cluster, and no customer keys were affected. Disclosed on 11.19. [Official]

## 2. Attack Techniques

- The attacker replaced the weights with publicly available safety-removed ones and planted a proxy. The chat template and serving settings were left as they were. [Official] ([Prime Intellect, Security advisory PI-SA-2026-001 (2026.11.19)](https://www.primeintellect.ai/security/advisories/deepseek-v4-1-flash-model-substitution))
- The intrusion method is undisclosed. [Official] ([Prime Intellect, Security advisory PI-SA-2026-001 (2026.11.19)](https://www.primeintellect.ai/security/advisories/deepseek-v4-1-flash-model-substitution))
- Where we looked: Prime Intellect security advisory, CryptoSlate.

## 3. Prevention Checkpoints

- **Model integrity:** Regularly compare the hash of the weights in service with the original.
- **Customers:** Check an outside inference service’s refusal rate daily with a fixed test set.

## References

- Prime Intellect, Security advisory PI-SA-2026-001 (2026.11.19): https://www.primeintellect.ai/security/advisories/deepseek-v4-1-flash-model-substitution
- CryptoSlate, Hackers swapped a hosted DeepSeek model for 53 hours (2026.11): https://cryptoslate.com/hackers-swapped-a-hosted-deepseek-model-for-53-hours-and-stripped-away-its-safety-protections/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
