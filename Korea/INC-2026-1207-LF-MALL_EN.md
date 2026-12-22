# [Incident Record] LF (LF Mall)

> Summary: 153,376 people, including IDs and encrypted passwords. Unauthorized access to the personal information processing system, details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-LF-MALL |
| Target | LF (LF Mall) |
| Category | Domestic |
| Occurred | 12.4 |
| Disclosed | 12.7 |
| Type | Unauthorized access |
| Damage | 153,376 people plus more confirmed on 12.15 (number undisclosed), including IDs and encrypted passwords |
| Cause | Unauthorized access to the personal information processing system, details undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- Unauthorized access to the personal information processing system, details undisclosed
- 12.4 Around 14:00, unauthorized access to the personal information processing system confirmed [Official]
- Accessing IPs blocked; reported to the PIPC, KISA and investigative authorities [Official]
- 12.7 Individual notification, password reset recommended [Reported]
- 12.15: Follow-up checks confirmed that data of more customers leaked in the same 12.4 unauthorized access (login ID, encrypted password, name, date of birth, mobile, gender, email). The number was not disclosed, and LF said it is still checking for further leaks. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: search: LF Mall personal information leak cause credential stuffing; search: LF Mall hacking unauthorized access details investigation; Dealsite, Sisa Economy and Digital Today articles (access method not stated); search: LF Mall hacking 150,000 passwords leaked cause parliamentary audit OR investigation; search: LF Mall personal information leak police investigation hacker IP access method; search: NHN Cloud breach customer LF Mall OR Danawa OR Daewoong link (no related reports)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check the accounts and allowed IPs for access to the personal information processing system.

## References

- Money Today Broadcasting (머니투데이방송), LF Mall leaks personal information of about 150,000 customers… including IDs and contact details (2026.12.7): https://news.mtn.co.kr/article/2026120715275774031
- Yonhap News (연합뉴스) (published by Korean Center), LF Mall personal information leak… 7 items including ID and mobile phone number (2026.12.7): https://www.koreancenter.or.kr/news/articleView.html?idxno=1450613
- SBS Biz, LF confirms additional customer data leak… names, contacts and more (2026.12.18): https://biz.sbs.co.kr/amp/article/20000353803
- Asia News Agency (아시아뉴스통신), LF confirms more customers affected by personal data leak (2026.12.19): https://www.anewsa.com/detail.php?number=3230221

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
