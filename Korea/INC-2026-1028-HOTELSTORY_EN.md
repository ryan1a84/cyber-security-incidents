# [Incident Record] Hotelstory (호텔스토리) (accommodation reservation management system)

> Summary: Customer reservation information, card information in some properties' memos. Abnormal queries of reservation information using exposed property accounts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1028-HOTELSTORY |
| Target | Hotelstory (accommodation reservation management system) |
| Category | Domestic |
| Occurred | 10.26 |
| Disclosed | 10.28 |
| Type | Property account misuse |
| Damage | Customer reservation information, card information in some properties' memos |
| Cause | Abnormal queries of reservation information using exposed property accounts |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.26: Between 9:29 and 10:31 a.m., there was unauthorized external access to the reservation management system. [Reported]
- 10.28: Reports said some properties' account information was exposed externally and used to query reservation information, leaking customers' names, mobile phone numbers, emails, booking numbers and stay information. Card-related information that some properties had entered directly in the 'Hotel Memo' field was also leaked. [Reported]
- 10.28: The company said it "is carrying out protective measures and checks on the related information," and that it reset passwords of affected accounts, notified individuals and reported to KISA. [Official]
- 10.28: The number of affected people and details of the card information were not disclosed and are under investigation. [Reported]

## 2. Attack Techniques

- Account information used by some properties was exposed externally, and the attacker used these accounts to access reservation information abnormally. The account exposure path was not disclosed. [Reported] ([Dailysecu (데일리시큐), Hotelstory hack leaks customer reservation and card information… signs of property account takeover (2026.10.28)](https://www.dailysecu.com/news/articleView.html?idxno=209143))
- Some properties had entered card-related information directly in the reservation management system's 'Hotel Memo' field, and this information was leaked too. [Reported] ([Dailysecu, Hotelstory hack leaks customer reservation and card information… signs of property account takeover (2026.10.28)](https://www.dailysecu.com/news/articleView.html?idxno=209143))
- The company advised property operators to change passwords, check shared account use and clean up departed employees' privileges. [Reported] ([Dailysecu, Hotelstory hack leaks customer reservation and card information… signs of property account takeover (2026.10.28)](https://www.dailysecu.com/news/articleView.html?idxno=209143))

## 3. Prevention Checkpoints

- **Property accounts:** Mandate two-factor authentication for property and booking channel accounts, and clean up shared accounts and departed employees' accounts.
- **Reservation queries:** Set alerts for bulk queries or downloads by one account in a short time and for logins from new IPs.
- **Hotel Memo:** Detect card number patterns in free-text fields to block storage, and destroy existing entries.

## References

- Dailysecu, Hotelstory hack leaks customer reservation and card information… signs of property account takeover (2026.10.28): https://www.dailysecu.com/news/articleView.html?idxno=209143
- Dailysecu, [Exclusive] Hotelstory hacked again… second customer personal data leak in November following October (2026.11.26): https://www.dailysecu.com/news/articleView.html?idxno=209782

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
