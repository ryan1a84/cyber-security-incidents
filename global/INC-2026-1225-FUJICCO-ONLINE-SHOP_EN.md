# [Incident Record] Fujicco (food maker online shop, Kobe, Japan)

> Summary: ~2.4 million shop customer records, some card numbers. Unauthorized outside access to online shop server, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-FUJICCO-ONLINE-SHOP |
| Target | Fujicco (food maker online shop, Kobe, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.25 |
| Type | Data leak |
| Damage | ~2.4 million shop customer records, some card numbers |
| Cause | Unauthorized outside access to online shop server, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Fujicco announced on December 25 that its online shop server had been accessed from outside and about 2.4 million customer records had leaked, including some stored credit card numbers. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([NHK, Kobe food maker Fujicco, over 2.4 million customer records leaked (2026.12)](https://news.web.nhk/newsweb/na/nd-20261225de97902))
- Where we looked: NHK (only the opening is public), Fujicco notice (not found).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once the cause is known, check public functions and the admin panel of the shop server first.
- **Stored card numbers:** Do not keep card numbers on the shop server. Replace them with payment provider tokens.

## References

- NHK, Kobe food maker Fujicco, over 2.4 million customer records leaked (2026.12.25): https://news.web.nhk/newsweb/na/nd-20261225de97902

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
