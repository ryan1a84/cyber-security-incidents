# [Incident Record] Flickr (USA)

> Summary: Possible exposure of members' names, emails, IPs and activity information. Vulnerability in the system of an email-sending outsourced processor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0206-FLICKR |
| Target | Flickr (USA) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.6 |
| Type | Data leak |
| Damage | Possible exposure of members' names, emails, IPs and activity information |
| Cause | Vulnerability in the system of an email-sending outsourced processor |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Photo sharing service Flickr announced that member information may have been exposed due to a vulnerability in the system of its email service outsourced processor [Official]. Passwords and card numbers were not affected, and the number of affected members was not disclosed [Official].

## 2. Attack Techniques

- On February 5, it was notified of a vulnerability in a system operated by the email service outsourced processor and blocked access to that system within a few hours. [Official] ([BleepingComputer, Flickr discloses potential data breach exposing users' names, emails (2026.2)](https://www.bleepingcomputer.com/news/security/flickr-discloses-potential-data-breach-exposing-users-names-emails/))
- The name of the outsourced processor and the details of the vulnerability were not disclosed. Potentially exposed items are names, emails, usernames, account type, IP, approximate location and activity history. [Official] ([BleepingComputer, Flickr discloses potential data breach exposing users' names, emails (2026.2)](https://www.bleepingcomputer.com/news/security/flickr-discloses-potential-data-breach-exposing-users-names-emails/))
- It said it would increase monitoring of the outsourced processor and reinforce its system architecture, and advised users to beware of phishing emails and change reused passwords. [Official] ([BleepingComputer, Flickr discloses potential data breach exposing users' names, emails (2026.2)](https://www.bleepingcomputer.com/news/security/flickr-discloses-potential-data-breach-exposing-users-names-emails/))

## 3. Prevention Checkpoints

- **Email outsourced processor:** Reduce the member fields passed to the sending provider to the minimum needed for sending.
- **Outsourced processor checks:** Put vulnerability notification and blocking procedures for external providers that receive member information into contracts, and check them regularly.

## References

- BleepingComputer, Flickr discloses potential data breach exposing users' names, emails (2026.2): https://www.bleepingcomputer.com/news/security/flickr-discloses-potential-data-breach-exposing-users-names-emails/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
