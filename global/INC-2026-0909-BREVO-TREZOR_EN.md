# [Incident Record] Trezor and others via Brevo (email delivery SaaS) (France)

> Summary: 120 email delivery SaaS accounts abused to send seed-stealing phishing from hardware wallet Trezor's official address. About 2,500 people clicked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0909-BREVO-TREZOR |
| Target | Trezor and others via Brevo (email delivery SaaS) (France) |
| Category | Overseas |
| Occurred | 9.9 |
| Disclosed | 9.9 |
| Type | Supply chain |
| Damage | 120 sending accounts abused, phishing sent to 347,000 Trezor subscribers |
| Cause | Unauthorized use of email delivery SaaS customer accounts; method undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Brevo is a newsletter and marketing email delivery SaaS. In a security incident on September 9, 120 customer accounts were used without authorization, and from one of them, the account of hardware wallet company Trezor, phishing emails were sent to about 347,000 subscribers [Reported].

## 2. Attack Techniques

- In the Brevo incident on September 9, 120 customer accounts were used without authorization, and the attacker sent emails through them. [Reported] ([BleepingComputer, Trezor: 347,000 users targeted in phishing attacks after Brevo breach (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-347-000-users-targeted-in-phishing-attacks-after-brevo-breach/))
- From the Trezor account, emails disguised as an 'STM32 chip vulnerability' warning went out under the name help@trezor.io, and the link had users install an app and then enter their wallet recovery phrase (seed). [Official] ([BleepingComputer, Trezor: 347,000 users targeted in phishing attacks after Brevo breach (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-347-000-users-targeted-in-phishing-attacks-after-brevo-breach/))
- About 347,000 subscribers were targeted, and about 2,500 clicked the link before Trezor took the domain down within 20 minutes. [Official] ([BleepingComputer, Trezor: 347,000 users targeted in phishing attacks after Brevo breach (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-347-000-users-targeted-in-phishing-attacks-after-brevo-breach/))
- Trezor suspended its Brevo account; how the Brevo accounts were breached (credentials, API keys, etc.) was not revealed. [Reported] ([BleepingComputer, Trezor: 347,000 users targeted in phishing attacks after Brevo breach (2026.9)](https://www.bleepingcomputer.com/news/security/trezor-347-000-users-targeted-in-phishing-attacks-after-brevo-breach/))

## 3. Prevention Checkpoints

- **Delivery SaaS accounts:** Apply MFA and IP restrictions to email delivery service accounts and reduce API key permissions to sending only.
- **Sending anomaly detection:** Require internal approval for bulk sends at unusual times or with unusual content.
- **Damage reduction:** Routinely announce that 'no email will ever ask for your seed', and in an incident warn immediately through a separate channel.

## References

- BleepingComputer, Trezor: 347,000 users targeted in phishing attacks after Brevo breach (2026.9.11): https://www.bleepingcomputer.com/news/security/trezor-347-000-users-targeted-in-phishing-attacks-after-brevo-breach/
- Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9.11): https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
