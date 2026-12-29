# [Incident Record] Together AI (AI inference service, US)

> Summary: Samples of June–July customer prompts leaked and keys inside them tested; count undisclosed. An AI coding agent committed a repository access key to public GitHub.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1121-TOGETHER-AI |
| Target | Together AI (AI inference service, US) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.21 |
| Type | Data leak |
| Damage | Samples of June–July customer prompts leaked and keys inside them tested; count undisclosed |
| Cause | An AI coding agent committed a repository access key to public GitHub |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- Prompt samples collected for testing were downloaded from a private Hugging Face repository. They came mainly from requests on 6.24, 7.4, 7.8 and 7.14. [Official]
- Disclosed on 11.21. The date of the key exposure and the number of customers and prompts were not given. [Official]
- The company said it understands the downloaded data has been deleted. [Reported]

## 2. Attack Techniques

- An AI coding agent committed a Hugging Face credential to the company’s public GitHub repository. Automated scanning caught it and the commit was reverted, but an outsider had already taken the key. [Official] ([Together AI, Security event: prompt leakage for requests in June and July of 2026 (2026.11.21)](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026))
- The attacker searched the prompts for keys to other services and tested them. Five of these were decoys planted by the security firm Dragos. [Official] ([Together AI, Security event: prompt leakage for requests in June and July of 2026 (2026.11.21)](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026))
- Where we looked: Together AI notice, TechInformed, BleepingComputer.

## 3. Prevention Checkpoints

- **AI coding agents:** Block agent-made commits with secret scanning before they are pushed.
- **Exposed keys:** Revoke the key at once; reverting the commit is not enough.

## References

- Together AI, Security event: prompt leakage for requests in June and July of 2026 (2026.11.21): https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026
- TechInformed, Together AI links prompt leak to AI coding agent (2026.11.24): https://techinformed.com/together-ai-links-prompt-leak-to-ai-coding-agent/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
