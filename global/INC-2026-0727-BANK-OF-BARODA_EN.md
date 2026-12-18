# [Incident Record] Bank of Baroda (뱅크 오브 바로다) (India)

> Summary: Unauthorized access to some data via a compromised employee email account at an Indian state-owned bank. Dark web sale claimed; no impact on core banking.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0727-BANK-OF-BARODA |
| Target | Bank of Baroda (India) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.27 |
| Type | Data leak |
| Damage | Access to some data via employee email; sale claimed |
| Cause | Employee email account taken over |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Indian state-owned Bank of Baroda said on X (formerly Twitter) on July 27 (Mon) that an employee email account had been taken over [Official].
- It said there was unauthorized access to "some data" but the core banking system was not affected. It did not say whether customer data was exfiltrated.

## 2. Attack Techniques

- One employee's email account was taken over, leading to unauthorized access to some data. How it was taken over was not disclosed. [Official] ([The Record, India's Bank of Baroda reports cybersecurity incident (2026.07)](https://therecord.media/india-bank-of-baroda-reports-cybersecurity-incident))
- The bank said the core banking system was not accessed or affected. [Official] ([The Record, India's Bank of Baroda reports cybersecurity incident (2026.07)](https://therecord.media/india-bank-of-baroda-reports-cybersecurity-incident))
- Researchers reported that customer information, corporate banking records, internal emails and loan documents were posted on a dark web forum. Authenticity has not been confirmed. [Claimed] ([The Record, India's Bank of Baroda reports cybersecurity incident (2026.07)](https://therecord.media/india-bank-of-baroda-reports-cybersecurity-incident))
- One roundup says an attacker named TripleX claimed to have taken about 1TB. [Claimed] ([CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.08)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026))

## 3. Prevention Checkpoints

- **Email accounts:** Apply phishing-resistant multi-factor authentication to employee email and block logins from overseas or unusual locations.
- **Documents in email:** Stop exchanging loan and audit documents as email attachments and move them to a document system that keeps access logs.

## References

- The Record, India's Bank of Baroda reports cybersecurity incident (2026.7.28): https://therecord.media/india-bank-of-baroda-reports-cybersecurity-incident
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
