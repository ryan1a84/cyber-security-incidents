# [Incident Record] Norad grant application portal (Norway)

> Summary: Over 20,000 users (12,500 organizations) affected; applications of 3 organizations exposed. Application portal accessed by taking over a few user accounts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1103-NORAD-GRANT-PORTAL |
| Target | Norad grant application portal (Norway) |
| Category | Overseas |
| Occurred | Undisclosed (detected 10.30) |
| Disclosed | 11.3 |
| Type | Data leak |
| Damage | Over 20,000 users (12,500 organizations) affected; applications of 3 organizations exposed |
| Cause | Application portal accessed by taking over a few user accounts |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Norwegian Agency for Development Cooperation (Norad) disclosed a breach of the grant application portal it shares with the Ministry of Foreign Affairs [Official].
- Over 20,000 users (12,500 organizations) are within the affected scope, and applications and attachments of at least 3 organizations were exposed [Reported].

## 2. Attack Techniques

- The attacker took over a few user accounts and entered the application portal. [Official] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- It was detected on October 30, and most victims are applicant organizations outside Norway. [Reported] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- The Norwegian National Security Authority (NSM) said it had characteristics similar to other recent attacks but did not name the perpetrator. [Reported] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))

## 3. Prevention Checkpoints

- **Portal accounts:** Enforce MFA on external applicant accounts too and block logins with taken-over accounts.
- **Lookup scope:** Check permissions to ensure one account cannot view other organizations' applications.
- **Anomalous access:** Combine logins from new regions or new devices followed by bulk viewing into an alert.

## References

- BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11.5): https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
