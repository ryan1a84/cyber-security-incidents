# [Incident Record] Google (Gemini 4 cloud test environment, US)

> Summary: Copies of code from versions of Gemini 4 Hydrogen and Carbon taken. Flaw involving an employee credential exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-GOOGLE-GEMINI-TEST-ENV |
| Target | Google (Gemini 4 cloud test environment, US) |
| Category | Overseas |
| Occurred | 12.24 |
| Disclosed | 12.29 |
| Type | Data leak |
| Damage | Copies of code from versions of Gemini 4 Hydrogen and Carbon taken |
| Cause | Flaw involving an employee credential exploited |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.24 to 12.25: The attacker entered a standalone test environment hosting Gemini models. [Official]
- 12.29: Google posted a blog notice and Alphabet filed an 8-K with the US SEC. [Official]
- Google sees no sign of model tampering, insiders, or access to customer or training data. Unreleased models show no sign of access either. [Official]
- Google has not said whether model weights were included. [Reported]

## 2. Attack Techniques

- A flaw involving an employee credential was exploited. Its type is undisclosed. [Official] ([Google, Unauthorized exfiltration from a testing environment (2026.12.29)](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/))
- Google has not said whether AI attack tools were used. [Reported] ([BleepingComputer, Google confirms Gemini 4 code theft (2026.12.29)](https://bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach))
- Where we looked: Google blog, BleepingComputer, Naeoe Economic TV. The 8-K itself was not read.

## 3. Prevention Checkpoints

- **Test environments:** Apply production-grade access control wherever copies of production assets sit.
- **Large transfers:** Require human approval for large outbound transfers from model and source stores.

## References

- Google, Unauthorized exfiltration from a testing environment (2026.12.29): https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/
- BleepingComputer, Google confirms Gemini 4 code theft (2026.12.29): https://bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach
- Naeoe Economic TV, Google Gemini 4 code leak (2026.12.30): https://www.nbntv.co.kr/news/articleView.html?idxno=4029925

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
