# [Incident Record] Yonsei University (연세대학교) (main website and academic system, second breach)

> Summary: 11 items of members' data confirmed leaked, incl. resident and account numbers; scale undisclosed; website and academic system down. Outside breach of servers with a ransom email; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-YONSEI-UNIV-2 |
| Target | Yonsei University (연세대학교) (main website and academic system, second breach) |
| Category | Domestic |
| Occurred | 12.24 |
| Disclosed | 12.24 |
| Type | Suspected ransomware |
| Damage | 11 items of members' data confirmed leaked, incl. resident and account numbers; scale undisclosed; website and academic system down |
| Cause | Outside breach of servers with a ransom email; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.24 about 12:00: Abnormal outside access to the main website was found. An email demanding money also arrived. [Reported]
- 12.24: Police were asked to investigate and the Seoul cyber unit examined the site. Police suspect ransomware. [Reported]
- 12.24 about 23:34: Members were emailed about a possible leak, and system access was limited to the campus network. [Reported]
- 12.25: The website outage continued. Students could not check grades or hand in work. [Reported]
- 12.25 about 21:00: The education ministry advised universities nationwide to block overseas IPs used in attacks. It said ransomware and web shell attacks were confirmed at major universities in the capital area and elsewhere. [Reported]
- 12.27: The university confirmed a leak and told members by text. The website and Yonsei Portal were accessed on 12.24 from 10:51 to 13:06. Eleven items leaked, including resident and account numbers, addresses, academic and military records; the number of people is undisclosed. [Reported]
- 12.27: The ransomware group Obsoft claimed on the dark web to have taken 420GB. The university has not confirmed it. [Claimed]
- No link to the October portal leak (INC-2026-1022-YONSEI-UNIV) has been confirmed. [Reported]
- 12.29: The Mirae Campus website was also breached. It is recorded separately (INC-2026-1231-YONSEI-MIRAE). [Reported]
- 12.30: Obsoft switched its dark web post to published. The authenticity and actual extent of the data are unconfirmed. [Claimed]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. Encryption and the attacking group are also unconfirmed. [Reported] ([DailySecu, Yonsei hacked again after two months (2026.12.25)](https://www.dailysecu.com/news/articleView.html?idxno=210495))
- It is not confirmed whether the outage came from ransomware or from the school's emergency block. [Reported] ([Boannews, Signs of another Yonsei hack after two months (2026.12.25)](https://www.boannews.com/news/articleView.html?idxno=148242))
- Where we looked: Newsis, DailySecu, Boannews, SBS.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First cut and check the routes and accounts between website and academic servers.
- **Grade data:** Compare with backups before restoring to rule out tampering.
- **Repeat breach:** Check again that accounts and keys from the October breach are gone.

## References

- DailySecu, Yonsei hacked again after two months (2026.12.25): https://www.dailysecu.com/news/articleView.html?idxno=210495
- Boannews, Signs of another Yonsei hack after two months (2026.12.25): https://www.boannews.com/news/articleView.html?idxno=148242
- DailySecu, Education ministry issues urgent security advice to universities (2026.12.26): https://www.dailysecu.com/news/articleView.html?idxno=210501
- Newsis, Yonsei server hack reported to police (2026.12.24): https://www.newsis.com/view/NISX20261224_0003923818
- SBS, Yonsei and Customs Service also breached (2026.12.25): https://news.sbs.co.kr/news/endPage.do?news_id=N1008909938
- Boannews, Yonsei confirms data leak (2026.12.27): https://www.boannews.com/news/articleView.html?idxno=148254
- Daily Secu, Yonsei appears on a dark web victim list (2026.12.27): https://www.dailysecu.com/news/articleView.html?idxno=210515
- DailySecu, Obsoft marks Yonsei post as published (2027.1.1): https://www.dailysecu.com/news/articleView.html?idxno=210655

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
