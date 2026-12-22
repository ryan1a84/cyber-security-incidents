# [Incident Record] SECTA9INE (섹타나인) (payment agency service)

> Summary: Buyer names, masked card numbers and card issuers; scale undisclosed. Customer information viewed via a compromised merchant admin account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1108-SECTANINE |
| Target | SECTA9INE (섹타나인) (payment agency service) |
| Category | Domestic |
| Occurred | 11.6 |
| Disclosed | 11.8 |
| Type | Admin account takeover |
| Damage | Buyer names, masked card numbers and card issuers; scale undisclosed |
| Cause | Customer information viewed via a compromised merchant admin account |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.6: Suspicious external access to the payment agency service was detected around 10 a.m. [Reported]
- 11.8: It announced that mobile phone numbers, names and bank account numbers may have leaked. [Official]
- 11.12: It said the investigation confirmed that buyer names, masked card numbers and card issuer information leaked due to a compromised merchant admin account. It explained that card PINs and CVCs did not leak, and did not disclose the scale of damage. [Official]

## 2. Attack Techniques

- The cause was a compromised merchant admin account. [Official] ([Boannews (보안뉴스), 'Happy Point operator' SECTA9INE under SPC Group leaks personal data (2026.11.12)](https://www.boannews.com/news/articleView.html?idxno=147199))
- The company said that in response it strengthened monitoring of abnormal payment requests and blocking of account change attempts. [Official] ([Boannews, 'Happy Point operator' SECTA9INE under SPC Group leaks personal data (2026.11.12)](https://www.boannews.com/news/articleView.html?idxno=147199))

## 3. Prevention Checkpoints

- **Merchant admin accounts:** Make MFA mandatory on the admin console, and limit the customer information a merchant account can see to that merchant's transactions only.
- **Abnormal login detection:** When a merchant admin login or account information change happens from a new IP or device, immediately require additional authentication and send an alert.
- **Lookup screens:** Mask bank account numbers and contacts on admin screens by default, and allow viewing the originals only after entering and logging a reason.

## References

- Boannews, 'Happy Point operator' SECTA9INE under SPC Group leaks personal data (2026.11.12): https://www.boannews.com/news/articleView.html?idxno=147199

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
