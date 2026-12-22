# [Incident Record] Modoojobs (모두의잡스) (Website)

> Summary: Main page defaced; whether customer data leaked is unconfirmed. Intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1115-MODOOJOBS |
| Target | Modoojobs (Website) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.15 |
| Type | Website defacement |
| Damage | Main page defaced; whether customer data leaked is unconfirmed |
| Cause | Intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.15: The main page of the website (modoojobs.co.kr) of Modoojobs, a professional-staff matching and lifestyle service company, was found to have been changed to a 'Hacked By The Null Society' page. [Reported]
- 11.15: The defaced page showed a link to the hacker group's Telegram channel and the nickname 'CaptainSmok3r', and the same nickname also appears in web shell sales promotion posts on this channel. Whether a web shell was used in this defacement was not confirmed. [Reported]
- 11.15: There was no incident notice from the operator, and whether customer data systems were accessed or data leaked was not confirmed. [Reported]

## 2. Attack Techniques

- The defaced page was in the name of 'The Null Society', and the displayed nickname 'CaptainSmok3r' also appears in web shell sales promotion posts on this group's Telegram channel. The intrusion method and entry point were not revealed. [Reported] ([Dailysecu (데일리시큐), Professional-staff matching site 'Modoojobs' hacked and website defaced… hacker is a web shell seller (2026.11.15)](https://www.dailysecu.com/news/articleView.html?idxno=209523))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; web search (Modoojobs The Null Society)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Find the defacement path through file-change monitoring of the web root and web shell checks, and check customer data DB access logs to announce whether data leaked.

## References

- Dailysecu, Professional-staff matching site 'Modoojobs' hacked and website defaced… hacker is a web shell seller (2026.11.15): https://www.dailysecu.com/news/articleView.html?idxno=209523

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
