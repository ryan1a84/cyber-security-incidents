# [Incident Record] Cleverbridge (Payment Platform, Germany)

> Summary: Payment card numbers, expiry dates and security codes copied; scale undisclosed. Unauthorized access to the payment platform; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1120-CLEVERBRIDGE |
| Target | Cleverbridge (Payment Platform, Germany) |
| Category | Overseas |
| Occurred | 11.4 |
| Disclosed | 11.20 |
| Type | Data leak |
| Damage | Payment card numbers, expiry dates and security codes copied; scale undisclosed |
| Cause | Unauthorized access to the payment platform; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Subscription and e-commerce payment platform Cleverbridge confirmed that card data stored in its systems was copied and began notifying customers on Friday [Official].
- Card numbers, expiry dates and security codes were included, and the scale of impact was not disclosed [Reported].

## 2. Attack Techniques

- It detected unauthorized activity on November 4 and restored the same day, and said there was no ransomware or encryption. [Official] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BankInfoSecurity weekly roundup, Cyber Management Alliance November roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing admin paths reaching the card data environment and whether payment pages were tampered with.
- **Card storage:** Do not store security codes, and replace card numbers with tokens.

## References

- BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11.26): https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
