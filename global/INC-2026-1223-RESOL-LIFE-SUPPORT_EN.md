# [Incident Record] Resol Life Support (employee benefits site; users incl. Chuo City workers' service corporation, Japan)

> Summary: 247,662 emails and 11,753 digital gift records possibly leaked; some gifts misused. Unauthorized access to the members' site; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-RESOL-LIFE-SUPPORT |
| Target | Resol Life Support (employee benefits site; users incl. Chuo City workers' service corporation, Japan) |
| Category | Overseas |
| Occurred | 12.12 |
| Disclosed | 12.23 |
| Type | Supply chain |
| Damage | 247,662 emails and 11,753 digital gift records possibly leaked; some gifts misused |
| Cause | Unauthorized access to the members' site; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.12–12.14: The "Members Navi" site was accessed without permission. It was suspended on 12.15. [Official]
- 12.23: The company disclosed it. Gift misuse may affect about 400 members, up to about 5 million yen, and will be fully compensated. [Official]
- 12.28: The Chuo City workers' service corporation in Tokyo said its members' data was also likely leaked. [Official]
- Leaks of names, addresses and login passwords could not be ruled out. [Official]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([Resol Holdings, Notice on Members Navi unauthorized access (2026.12.23)](https://www.resol.jp/news/contents/20261223/pdf/20261223_notification.pdf))
- Where we looked: Resol Holdings notice, Chuo City notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Decrypt digital gift codes only just before display.
- **Benefits vendors:** Public bodies should cut the member data they pass to benefits vendors.

## References

- Resol Holdings, Notice on Members Navi unauthorized access (2026.12.23): https://www.resol.jp/news/contents/20261223/pdf/20261223_notification.pdf
- Chuo City, Tokyo, Notice on Life Support Club unauthorized access (2026.12.28): https://www.city.chuo.lg.jp/a0016/shigoto/koyouroudou/kinrousha/kosyaosirase.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
