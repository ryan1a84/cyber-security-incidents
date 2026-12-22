# [Incident Record] Paysoft (페이소프트) (recurring payment / donation management service)

> Summary: 6,694 payers; consent forms including card numbers and expiry dates. Account access via account recovery / password reset vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1201-PAYSOFT |
| Target | Paysoft (recurring payment / donation management service) |
| Category | Domestic |
| Occurred | 11.28 |
| Disclosed | 12.1 |
| Type | Abuse of account recovery process |
| Damage | 6,694 payers; consent forms including card numbers and expiry dates |
| Cause | Account access via account recovery / password reset vulnerability |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-19 |

## 1. Incident Overview

- 11.28: From November 28 to early morning of the 29th, the attacker exploited a vulnerability in the account recovery / password reset process to access some accounts. [Reported]
- 11.30: Around 8:45 p.m., the company confirmed that an outside attacker had accessed recurring payment consent form image files. [Reported]
- 12.1: It announced the leak on its website and reported to KISA and the PIPC, then individually notified client organizations on 12.2 and affected payers on 12.3. [Reported]
- 12.3: In a revised notice it put the number affected at 6,694 (up to 555 per client organization). The data includes names, dates of birth, contact details, card numbers, expiry dates, etc., but not CVCs or payment passwords. [Reported]
- 12.18 (chain): EduClick (에듀클릭), the academy management platform run by PaySoft, is running a reduced homepage after this incident, with existing users using a separate login page. Whether academy students' and parents' data leaked separately is not confirmed. [Reported]

## 2. Attack Techniques

- The attacker exploited a vulnerability in the account recovery / password reset process to access some accounts. [Reported] ([Dailysecu (데일리시큐), Paysoft hacking leaks personal data of 6,694 people… damage spreads to donation groups and merchants (2026.12.8)](https://www.dailysecu.com/news/articleView.html?idxno=210058))
- The attacker then took recurring payment consent form image files with poorly managed access permissions; the DB did not store full card/bank account numbers, but application form images containing the same data were kept separately. [Reported] ([Dailysecu, Paysoft hacking leaks personal data of 6,694 people… damage spreads to donation groups and merchants (2026.12.8)](https://www.dailysecu.com/news/articleView.html?idxno=210058))
- The linked donation payment company Hyosung FMS (효성에프엠에스) also disclosed abnormal access on 11.28, but any link between the two incidents or overlap of victims has not been confirmed. [Reported] ([Dailysecu, Paysoft hacking leaks personal data of 6,694 people… damage spreads to donation groups and merchants (2026.12.8)](https://www.dailysecu.com/news/articleView.html?idxno=210058))

## 3. Prevention Checkpoints

- **Account recovery process:** Perform account recovery / password reset only through a one-time token sent to the registered contact, and require additional authentication for new-device logins right after a reset.
- **Image file access:** Serve consent form images only after verifying on the server the permission of the client organization they belong to, and alert on bulk viewing.
- **Minimize retention:** As the company stated, delete consent form images after sending them to the payment institution, and destroy any remaining past images in bulk.

## References

- Dailysecu, Paysoft hacking leaks personal data of 6,694 people… damage spreads to donation groups and merchants (2026.12.8): https://www.dailysecu.com/news/articleView.html?idxno=210058
- Dailysecu (데일리시큐), Academy management platform 'EduClick' runs reduced homepage after personal data leak incident (2026.12.18): https://www.dailysecu.com/news/articleView.html?idxno=210352

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
