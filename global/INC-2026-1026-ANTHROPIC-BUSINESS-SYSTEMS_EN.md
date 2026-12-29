# [Incident Record] Anthropic (sales, HR and IT business systems, US)

> Summary: Enterprise customer names, emails, account IDs, plans and spending, incl. about 100 Korean corporate accounts. A security firm’s AI agents got in through flaws in third-party business software.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1026-ANTHROPIC-BUSINESS-SYSTEMS |
| Target | Anthropic (sales, HR and IT business systems, US) |
| Category | Overseas |
| Occurred | 10.8 |
| Disclosed | 10.26 |
| Type | Unauthorized access |
| Damage | Enterprise customer names, emails, account IDs, plans and spending, incl. about 100 Korean corporate accounts |
| Cause | A security firm’s AI agents got in through flaws in third-party business software |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 10.8: the US security startup Cathedral used AI agents to reach some of Anthropic’s sales, HR and IT systems. The company learned of it on 10.10 and cut off access that day. [Reported]
- The Washington Post reported it on 10.26. The company notified Korea’s privacy regulator on 10.31 and enterprise customers on 11.7. The regulator opened an investigation on 11.10. [Reported]
- Cathedral’s draft report also mentions employee pay and meeting transcripts. [Claimed] The company said chats, source code and model weights were not accessed. [Reported]
- The two sides disagree on whether this was authorized research. The company said it broke the rules of its outside research program; Cathedral said it followed research standards. [Reported]

## 2. Attack Techniques

- The AI agents found flaws in third-party administration and sales software and reached internal systems in under 12 hours. The software was not named. [Reported] ([Decrypt, AI agents hack Anthropic business systems in 12 hours (2026.10.26)](https://decrypt.co/381860/ai-agents-hack-anthropic-business-systems-12-hours))
- The company said it found no evidence that anyone else used the flaws. [Reported] ([ZDNet Korea, Anthropic faces personal data leak investigation (2026.11.10)](https://zdnet.co.kr/view?no=20261110172815))
- Where we looked: iNews24, ZDNet Korea, Digital Daily, Decrypt, eSecurity Planet. The Washington Post article itself was not read.

## 3. Prevention Checkpoints

- **Business SaaS:** Treat sales and HR systems as systems holding customer data, and review their access logs and integrations.
- **Korean corporate customers:** Watch for phishing about billing or account changes aimed at account managers.

## References

- iNews24, Anthropic reports leak of over 100 Korean corporate accounts (2026.11.09): https://inews24.com/view/2024097
- ZDNet Korea, Anthropic faces personal data leak investigation (2026.11.10): https://zdnet.co.kr/view?no=20261110172815
- Decrypt, AI agents hack Anthropic business systems in 12 hours (2026.10.26): https://decrypt.co/381860/ai-agents-hack-anthropic-business-systems-12-hours

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
