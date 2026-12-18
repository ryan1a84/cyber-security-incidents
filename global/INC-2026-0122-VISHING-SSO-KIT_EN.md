# [Incident Record] Vishing-linked SSO phishing kit campaign (multiple countries)

> Summary: Phishing kits synchronized in real time with phone calls bypass MFA on Okta, Google and Microsoft accounts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0122-VISHING-SSO-KIT |
| Target | Vishing-linked SSO phishing kit campaign (multiple countries) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.22 |
| Type | Account takeover campaign |
| Damage | SSO account takeover and MFA bypass (scale undisclosed) |
| Cause | Vishing used to induce MFA approval and OTP entry |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On January 22, Okta warned that phishing kits that change screens in real time to match vishing calls are being sold as a service and target Okta, Google, Microsoft and cryptocurrency service accounts [Official].

## 2. Attack Techniques

- After researching the target, the attacker calls while spoofing the company's or support center's number and pretending to be IT or security staff. [Official] ([Okta Threat Intelligence, Analysis of phishing kits that move in step with vishing calls (2026.1)](https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/))
- The ID and password the victim enters are immediately fed into the real login page to see which MFA appears, and the same screen is shown in the victim's browser to induce push approval or OTP entry. [Official] ([Okta Threat Intelligence, Analysis of phishing kits that move in step with vishing calls (2026.1)](https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/))
- Even number matching push is defeated if the attacker asks for the number during the call. [Official] ([Okta Threat Intelligence, Analysis of phishing kits that move in step with vishing calls (2026.1)](https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/))
- The kits are sold as a service and used by multiple intrusion groups. [Official] ([Okta Threat Intelligence, Analysis of phishing kits that move in step with vishing calls (2026.1)](https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/))

## 3. Prevention Checkpoints

- **Phishing-resistant MFA:** Prioritize FIDO2 passkeys or device-bound authentication for admin and employee SSO.
- **Access location restrictions:** Block logins via anonymization services and allowlist the internal network.
- **Phone authentication principle:** Announce the principle that the helpdesk never calls first to request MFA approval.

## References

- Okta Threat Intelligence, Analysis of phishing kits that move in step with vishing calls (2026.1): https://www.okta.com/blog/threat-intelligence/phishing-kits-adapt-to-the-script-of-callers/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
