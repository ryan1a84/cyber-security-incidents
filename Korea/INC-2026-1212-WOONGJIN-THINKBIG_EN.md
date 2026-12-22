# [Incident Record] Woongjin Thinkbig (웅진씽크빅) (Smart All)

> Summary: 5,441 records plus 10 more systems added on 12.19 (count undisclosed), including children's information, employee salaries, encrypted resident registration numbers and account data. API permissions for 4 services taken over; circumstances undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1212-WOONGJIN-THINKBIG |
| Target | Woongjin Thinkbig (Smart All) |
| Category | Domestic |
| Occurred | 12.3 |
| Disclosed | 12.12 |
| Type | API permission takeover |
| Damage | 5,441 records plus 10 systems added on 12.19, including encrypted resident registration numbers and account data |
| Cause | API permissions for 4 services taken over; circumstances undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-21 |

## 1. Incident Overview

- API access permissions for 4 Smart All-related services were taken over and used for lookups [Reported].
- Access on December 3 → first notice of 212 records on December 4 → additional HR information leak confirmed on December 11 → re-notice of 5,441 records on December 12 [Official].
- Around 10:44 on 12.7 an outsider viewed personal data without permission, and the company confirmed this around 21:00 on 12.16. Whether access continued after the first breach, and whether it was the same attacker, is unconfirmed [Reported].
- 12.19 18:09: The company revised its notice again and added leaks from 10 services and systems (internal admin site, customer email history, HR system, teacher recruiting, Woongjin Junior, the book author and creator settlement sites, brand site downloads, certificate downloads, the after-sales site). Encrypted resident registration numbers, account data, CI, DI and L.POINT card numbers are newly included, and the harm now reaches employees, teachers and book authors. New counts and the total number of people were not disclosed [Reported].
- If customer services and HR information were viewed with the same permission, API permissions appear not to have been separated by service [Inferred].

## 2. Attack Techniques

- The December 3 attack lasted about 7 hours and was only recognized more than 5 hours after it ended. [Reported] ([IB Tomato (IB토마토), Woongjin Thinkbig's head of IT also oversees security (2026.12.10)](https://www.ibtomato.com/ExternalView.aspx?no=20393&type=1))
- Of the 212 records in the first leak on December 3, 37 employee records included name, ID and password. [Reported] ([Yonhap News (연합뉴스) (published by Korean Center (한민족센터)), Woongjin Thinkbig additional leak confirmed (2026.12.9)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1451804))
- On December 5, a leak of IDs, encrypted passwords and child/parent codes from the AI Speaking Book Pad app was recognized. [Reported] ([Yonhap News (published by Korean Center), Woongjin Thinkbig additional leak confirmed (2026.12.9)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1451804))
- The API takeover on the 3rd was only confirmed on December 7. [Reported] ([Yonhap News (published by Korean Center), Woongjin Thinkbig additional leak confirmed (2026.12.9)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1451804))
- The services targeted through API abuse grew to five: diagnostic assessment, LMS, one-on-one talk, CP service and AI Speaking. [Reported] ([Herald Economy (헤럴드경제), Woongjin Thinkbig leaked services grow to 5 (2026.12.11)](https://www.heraldk.com/article/2026121102270317857))
- On December 6, a separate service, Ttalgikong (딸기콩), had its personal information DB accessed through unauthorized access to a cloud server. [Reported] ([Yonhap News (published by Korean Center), Woongjin Thinkbig leaks personal information again (2026.12.11)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1453082))

- The 12.19 additions include systems unlike the customer services, such as HR and author settlement, so one permission or path may have reached several internal systems. [Inferred] ([Dailysecu (데일리시큐), Woongjin Thinkbig breach widens again… encrypted resident registration numbers and account data leaked (2026.12.20)](https://www.dailysecu.com/news/articleView.html?idxno=210374))

## 3. Prevention Checkpoints

- **API permissions:** Split Smart All service API permissions by service and separate them from HR information. (based on inferred path)
- **API calls:** Immediately detect calls that consecutively query multiple services with one permission.
- **Employee passwords:** Ensure employee passwords are not included in lookup responses.
- **Lingering access:** Access can continue after the first fix, as the 12.7 lookup shows, so revoke all API keys and admin sessions at once right after an incident.

## References

- Dailysecu (데일리시큐), Woongjin Thinkbig revised notice: 5,441 records (2026.12.12): https://www.dailysecu.com/news/articleView.html?idxno=210197
- IB Tomato, Woongjin Thinkbig's head of IT also oversees security (2026.12.10): https://www.ibtomato.com/ExternalView.aspx?no=20393&type=1
- Yonhap News (published by Korean Center), Woongjin Thinkbig additional leak confirmed (2026.12.9): https://www.koreancenter.or.kr/news/articleView.html?idxno=1451804
- Herald Economy, Woongjin Thinkbig leaked services grow to 5 (2026.12.11): https://www.heraldk.com/article/2026121102270317857
- Yonhap News (published by Korean Center), Woongjin Thinkbig leaks personal information again (2026.12.11): https://www.koreancenter.or.kr/news/articleView.html?idxno=1453082
- Dailysecu (데일리시큐), Woongjin Thinkbig breach widens again… encrypted resident registration numbers and account data leaked (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210374

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
