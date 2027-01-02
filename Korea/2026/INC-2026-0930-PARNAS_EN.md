# [Incident Record] Parnas Hotel & Resorts (파르나스호텔앤리조트) (Parnas Rewards)

> Summary: Number of members unconfirmed (about 360,000 in total), including reservation information. Unauthorized access to member information by an external third party; intrusion method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0930-PARNAS |
| Target | Parnas Hotel & Resorts (Parnas Rewards) |
| Category | Domestic |
| Occurred | 9.24~9.25 |
| Disclosed | 9.30 |
| Type | Web service intrusion |
| Damage | Number of members unconfirmed (about 360,000 in total), including reservation information |
| Cause | Unauthorized access to member information by an external third party; intrusion method undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- Unauthorized access to member information by an external third party; intrusion method undisclosed
- Unauthorized access recognized around 00:00 on 9.27; reported to the PIPC and KISA on 9.29 [Reported]
- ID, member ID number, name, gender, birth year, reservation information, mobile phone and email leaked [Reported]
- Notice warning of WhatsApp impersonation payment requests exploiting reservation information [Official]
- 12.31: The hotel reported findings on the 12.4 dining reservation case. The scope grew to room bookings and stays, payment and refund history, and membership tier. It is not a new hack, and the number of people is undisclosed. [Reported]

## 2. Attack Techniques

- On December 4 there was another, separate unauthorized access to the food and beverage reservation system. [Reported] ([Kuki News (쿠키뉴스), Parnas Hotel customer personal information leaked… names, contacts and even reservation information (2026.12.7)](https://kukinews.com/article/view/kuk202612070228))
- In the December case, food and beverage reservation and in-room dining usage information was viewed. [Reported] ([Kuki News, Parnas Hotel customer personal information leaked… names, contacts and even reservation information (2026.12.7)](https://kukinews.com/article/view/kuk202612070228))
- For both the September and December cases, the intrusion method and path were not disclosed. [Reported] ([Kuki News, Parnas Hotel customer personal information leaked… names, contacts and even reservation information (2026.12.7)](https://kukinews.com/article/view/kuk202612070228))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check the external access paths and admin accounts of the Rewards member system first.
- **Reservation systems:** After the first incident, also check other reservation systems such as food and beverage reservations.

## References

- Money Today (머니투데이), Parnas Hotel leaks personal information in hack… PIPC and KISA launch investigation (2026.9.30): https://www.mt.co.kr/culture/2026/09/30/2026093009550221206
- Dailysecu (데일리시큐), Parnas Hotel Rewards member information leaked; beware of impersonation payments exploiting reservation information (2026.10.1): https://www.dailysecu.com/news/articleView.html?idxno=208688
- Kuki News, Parnas Hotel customer personal information leaked… names, contacts and even reservation information (2026.12.7): https://kukinews.com/article/view/kuk202612070228
- DailySecu, Parnas Hotel leak widens (2027.1.1): https://www.dailysecu.com/news/articleView.html?idxno=210640

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
