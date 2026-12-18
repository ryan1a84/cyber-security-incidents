# [Incident Record] SV Tax Corporation (세무법인 에스브이) (tax/bookkeeping platform Jobis (자비스))

> Summary: Business owners' resident registration numbers (encrypted), payroll, card numbers, joint certificate data. Illegal access by an outside hacker, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1105-JOBIS |
| Target | SV Tax Corporation (tax/bookkeeping platform Jobis) |
| Category | Domestic |
| Occurred | 11.2 |
| Disclosed | 11.5 |
| Type | Illegal external access |
| Damage | Business owners' resident registration numbers (encrypted), payroll, card numbers, joint certificate data |
| Cause | Illegal access by an outside hacker, intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.5: The company learned of the incident through the hacker's extortion email, and initially announced that the hacker had impersonated Jobis to send a false leak notification email. On the same day it stopped all service functions and blocked the access path. [Official]
- 11.6: A follow-up investigation confirmed illegal external access from 11.2 to 11.5, and it notified that business owner, employee, payment and joint certificate data had been or may have been leaked. [Official]
- 11.7: It was reported that it revoked billing keys with the PG company, reported to the PIPC and KISA, and said the hacker's claimed theft of Samjjeomsam (삼쩜삼) data was unrelated. [Reported]

## 2. Attack Techniques

- There was illegal access by an outside hacker from November 2 to 5; the specific intrusion path has not been disclosed. [Official] ([Boannews (보안뉴스), Jobis, which called it 'impersonation', was actually breached... leak of joint certificate and payment data confirmed (2026.11.7)](https://www.boannews.com/news/articleView.html?idxno=147080))
- The company first learned of the incident through an extortion email sent by the hacker. [Official] ([Dailysecu (데일리시큐), Tax/bookkeeping platform 'Jobis' hacked; concerns over leak of business owners' resident registration numbers, payroll, payment and joint certificate data (2026.11.7)](https://www.dailysecu.com/news/articleView.html?idxno=209356))
- The hacker claimed to have also stolen Samjjeomsam customer data, but the company said it was unrelated. [Claimed] ([Boannews, Jobis, which called it 'impersonation', was actually breached... leak of joint certificate and payment data confirmed (2026.11.7)](https://www.boannews.com/news/articleView.html?idxno=147080))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Boannews; Dailysecu

## 3. Prevention Checkpoints

- **Cause undisclosed:** Encrypt data that can be abused immediately, such as joint certificates and billing keys, with separate keys and store it separately, and apply multi-factor authentication to accounts that access production servers.
- **Catch it earlier:** Set alerts that detect bulk queries/exfiltration and off-hours access so you notice before an extortion email arrives.

## References

- Boannews, Jobis, which called it 'impersonation', was actually breached... leak of joint certificate and payment data confirmed (2026.11.7): https://www.boannews.com/news/articleView.html?idxno=147080
- Dailysecu, Tax/bookkeeping platform 'Jobis' hacked; concerns over leak of business owners' resident registration numbers, payroll, payment and joint certificate data (2026.11.7): https://www.dailysecu.com/news/articleView.html?idxno=209356

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
