# [Incident Record] teket (e-ticketing; used by Kyoto, Tachikawa and others, Japan)

> Summary: 3,092,473 emails and 2,249,280 names; some birth dates, phones and addresses. Unauthorized access to the member management system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1108-TEKET |
| Target | teket (e-ticketing; used by Kyoto, Tachikawa and others, Japan) |
| Category | Overseas |
| Occurred | 11.5 (confirmed) |
| Disclosed | 11.8 |
| Type | Data leak |
| Damage | 3,092,473 emails and 2,249,280 names; some birth dates, phones and addresses |
| Cause | Unauthorized access to the member management system; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 11.5: Judging unauthorized access likely, it stopped the service at 20:30. It was disclosed on 11.8. [Reported]
- Figures are from the second report on 11.19. They count items, not people. [Reported]
- Public venues such as Kyoto Art Center and Kyoto City Symphony Orchestra are included. Tachikawa concerts account for 183 and 662 records. [Official]
- Kyoto Prefecture (about 160), Yokohama's Kanagawa Ward (about 120) and Obanazawa (up to 44) also warned of possible leaks. [Reported]

## 2. Attack Techniques

- The member management system was breached. On 11.17 the company said it had found and fixed the entry path, without details. [Reported] ([Joho Security Banzai, counts in the teket second report (2026.11)](https://kuniyon.blogspot.com/2026/11/teket202611.html))
- Where we looked: piyolog, Kyoto and Tachikawa notices, a security blog. The teket notice body did not load.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Organizations using ticket services should check that data from past events is deleted.

## References

- piyolog, summary of the teket breach (2026.11.11): https://piyolog.hatenadiary.jp/entry/2026/11/11/075305
- Kyoto City, leak caused by unauthorized access to teket (2026.11.9): https://www.city.kyoto.lg.jp/bunshi/page/0000360015.html
- Tachikawa City, leak of concert applicants (2026.12): https://www.city.tachikawa.lg.jp/kanko/bunka/1003079/1003105/1029000.html
- Joho Security Banzai, counts in the teket second report (2026.11): https://kuniyon.blogspot.com/2026/11/teket202611.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
