# [Incident Record] Korean Library Association (한국도서관협회) (website members)

> Summary: An estimated 3,283 member records, including CI, contact numbers and home addresses. Unauthorized access to the website by an external attacker; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-KOREA-LIB-ASSOC |
| Target | Korean Library Association (website members) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.27 |
| Type | Unauthorized website access |
| Damage | An estimated 3,283 member records, including CI, contact numbers and home addresses |
| Cause | Unauthorized access to the website by an external attacker; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.25: The association became aware of unauthorized access to its website by an external attacker. [Reported]
- 11.27: It reportedly notified affected members individually of the personal data leak by email and text message. [Reported]
- 11.29: Dailysecu (데일리시큐) reported that an estimated 3,283 records out of about 10,000 members were leaked, including names, dates of birth, IDs, CI, mobile numbers, emails, home addresses and optional information such as employer and career. Whether passwords themselves were leaked was not confirmed. [Reported]

## 2. Attack Techniques

- The initial intrusion time and method were not confirmed; during the response the association temporarily suspended and fixed its password recovery function, but whether this was the intrusion path was not revealed. [Reported] ([Dailysecu, [Exclusive] Signs of hacking on Korean Library Association website… an estimated 3,283 member personal data records leaked, including CI (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209827))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu original article; no company notice or regulator link in the article body; the association's original notice not obtained (the article also states it could not be obtained)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check whether the password recovery and identity verification flows return other members' information, and whether member lookup pages have object-level authorization checks (IDOR) (based on inferred path).
- **Cause undisclosed:** Destroy CI if there is no need to keep it after identity verification, and encrypt it separately if retained.

## References

- Dailysecu, [Exclusive] Signs of hacking on Korean Library Association website… an estimated 3,283 member personal data records leaked, including CI (2026.11.29): https://www.dailysecu.com/news/articleView.html?idxno=209827

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
