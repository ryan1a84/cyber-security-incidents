# [Incident Record] DK Techin (디케이테크인) (Kakao Work)

> Summary: Employee contacts and original email bodies and attachments leaked. Abnormal system access by an external attacker; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-KAKAOWORK |
| Target | DK Techin (디케이테크인) (Kakao Work) |
| Category | Domestic |
| Occurred | 11.9 |
| Disclosed | 11.13 |
| Type | Collaboration service intrusion |
| Damage | Employee contacts and original email bodies and attachments leaked |
| Cause | Abnormal system access by an external attacker; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Abnormal system access by an external attacker; intrusion path undisclosed
- 11.9 abnormal access by an external attacker to the Kakao Work system [Reported]
- Included email subjects, bodies and original attachments, encrypted chat messages, etc. [Official]
- External access path blocked, password change recommended, scope of damage under investigation [Official]

## 2. Attack Techniques

- The incident happened right after Kakao took over Kakao Work operations from DK Techin on November 1. [Reported] ([iNews24 (아이뉴스24), Kakao Work personal data leak…original emails and attachments apparently included (2026.11.13)](https://inews24.com/view/2026015))
- The breached system was on the side of DK Techin, which continued to handle license supply. [Reported] ([Byline Network (바이라인네트워크), Kakao Work personal data leak (2026.11.13)](https://byline.network/2026/11/13-725/))
- Kakao Enterprise said no password leak has been confirmed so far. [Official] ([Byline Network, Kakao Work personal data leak (2026.11.13)](https://byline.network/2026/11/13-725/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review external access paths to the license supplier's (DK Techin) systems.
- **Operations handover:** At the time of handover, clean up the previous operator's accounts and integration permissions together.

## References

- iNews24, Kakao Work, personal data leak…original emails and attachments apparently included (2026.11.13): https://inews24.com/view/2026015
- Money Today Broadcasting (머니투데이방송), Kakao's work messenger 'Kakao Work' hacked…personal data leaked (2026.11.13): https://news.mtn.co.kr/article/2026111316025361380
- CEO Score Daily (CEO스코어데일리), Names, contacts and emails leaked in Kakao Work hack (2026.11.13): https://ceoscoredaily.com/page/view/2026111317384459743
- Byline Network, Kakao Work personal data leak (2026.11.13): https://byline.network/2026/11/13-725/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
