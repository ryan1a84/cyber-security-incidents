# [Incident Record] BridgePay Network Solutions (USA)

> Summary: Payment gateway fully down, merchants and local governments unable to take card payments. Ransomware, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0206-BRIDGEPAY |
| Target | BridgePay Network Solutions (USA) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.6 |
| Type | Ransomware |
| Damage | Payment gateway fully down, merchants and local governments unable to take card payments |
| Cause | Ransomware, intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Ransomware brought down the entire payment gateway of US payment processor BridgePay [Official]. Restaurants, retailers and local government payment portals using this gateway all lost the ability to take card payments at once, a chain incident in which one company's outage spread to many organizations [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- In a February 6 security notice the company confirmed ransomware as the cause of the company-wide service outage and said it could not promise a time for full recovery. [Official] ([Infosecurity Magazine, BridgePay confirms ransomware as cause of outage (2026.2)](https://www.infosecurity-magazine.com/news/bridgepay-confirms-ransomware/))
- It said initial forensics found no card data leak and that data the attacker may have accessed was encrypted. [Official] ([Infosecurity Magazine, BridgePay confirms ransomware as cause of outage (2026.2)](https://www.infosecurity-magazine.com/news/bridgepay-confirms-ransomware/))
- The city of Palm Bay, Florida announced that its online bill payment portal was down because of the outage, and several merchants accepted cash only. [Reported] ([Infosecurity Magazine, BridgePay confirms ransomware as cause of outage (2026.2)](https://www.infosecurity-magazine.com/news/bridgepay-confirms-ransomware/))
- The company said it is investigating together with the FBI and the Secret Service (USSS). [Reported] ([Kaseya, The Week in Breach News 02/18/26 (2026.2)](https://www.kaseya.com/blog/the-week-in-breach-news-02-18-26/))
- Where we looked: reports citing the BridgePay notice (Infosecurity Magazine), Kaseya weekly roundup, CM-Alliance February roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** For systems many clients depend on, such as payment relays, first check externally exposed points and admin accounts.
- **Client continuity:** Prepare a backup PG and offline authorization procedure in advance in case the payment processor fails.

## References

- Infosecurity Magazine, BridgePay confirms ransomware as cause of outage (2026.2): https://www.infosecurity-magazine.com/news/bridgepay-confirms-ransomware/
- Kaseya, The Week in Breach News 02/18/26 (2026.2): https://www.kaseya.com/blog/the-week-in-breach-news-02-18-26/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
