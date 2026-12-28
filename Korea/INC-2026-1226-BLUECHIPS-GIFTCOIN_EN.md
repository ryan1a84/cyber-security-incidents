# [Incident Record] BlueChips (블루칩스) (GiftCoin prepaid and gift card platform)

> Summary: Transactions of about 1,435 members, up to about 930 more, and stores' encrypted private keys. Misuse of an old admin account and of the member search feature.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1226-BLUECHIPS-GIFTCOIN |
| Target | BlueChips (블루칩스) (GiftCoin prepaid and gift card platform) |
| Category | Domestic |
| Occurred | 2025.9.30 |
| Disclosed | 12.26 |
| Type | Admin account misuse |
| Damage | Transactions of about 1,435 members, up to about 930 more, and stores' encrypted private keys |
| Cause | Misuse of an old admin account and of the member search feature |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 2025.9.30: Five accounts including an admin account were logged into and 100 points were moved. Logs are missing, so the leak scope is unknown. [Reported]
- 11.8: An old admin account was used to download a transaction file on about 1,435 members. [Reported]
- 12.23 11:26–14:54: Up to about 930 members' data is thought to have leaked through member search and store lookup. [Reported]
- 12.26: A notice was posted. It was reported to KISA and the PIPC. [Reported]

## 2. Attack Techniques

- The November attack used an old admin account that had not been removed. How it was taken is undisclosed. [Reported] ([Daily Secu, BlueChips GiftCoin breached three times (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210534))
- The December attack abused a member search open to ordinary members. The company removed it and added admin two-step login. [Reported] ([Daily Secu, BlueChips GiftCoin breached three times (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210534))
- Where we looked: Daily Secu (citing the company notice).

## 3. Prevention Checkpoints

- **Old admin accounts:** Delete unused admin accounts at once and put MFA on the rest.
- **Member search:** Do not let ordinary members look up other members' contacts.
- **Store private keys:** Reissue them even if encrypted and block the old keys.

## References

- Daily Secu, BlueChips GiftCoin breached three times (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210534

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
