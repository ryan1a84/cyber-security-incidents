# [Incident Record] Boryung Cord Blood Bank (보령제대혈은행)

> Summary: Possible leak of mothers' and spouses' resident registration numbers, etc.; scale undisclosed. Ransomware infection of personal data processing system; intrusion path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0923-BORYUNG-CORDBLOOD |
| Target | Boryung Cord Blood Bank (보령제대혈은행) |
| Category | Domestic |
| Occurred | 9.20 |
| Disclosed | 9.23 |
| Type | Ransomware |
| Damage | Possible leak of mothers' and spouses' resident registration numbers, etc.; scale undisclosed |
| Cause | Ransomware infection of personal data processing system; intrusion path under investigation |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Ransomware infection of personal data processing system; intrusion path under investigation
- Possible leak from around 00:40 on 9.20; multiple server errors and locked files confirmed [Reported]
- Voluntarily reported to KISA; individual text notifications planned if a leak is confirmed [Official]
- Subscribers who joined before 2016.7 have more items, such as spouse's resident registration number and work phone [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Alpha Economy original; hendryadrian.com repost (citing Channel A; ransomware family and intrusion path not stated); search: Boryung Cord Blood Bank ransomware group claim; search: Boryung cord blood ransomware leak site claim (no entry for this victim confirmed on ransomware.live etc.); search: Boryung Cord Blood Bank ransomware investigation result cause; search: Boryung Cord Blood Bank hacking personal data leak confirmation notice October

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review external access paths and admin accounts of the personal data processing system.
- **Past subscriber data:** Clean up excessive items such as spouses' resident registration numbers of subscribers who joined before 2016.

## References

- Alpha Economy (알파경제) (repost of Meditoday (메디투데이)), Ransomware attack on Boryung Cord Blood Bank…concerns over leak of mothers' and babies' personal data (2026.9.24): https://www.alphabiz.co.kr/news/articleView.html?idxno=190398

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
