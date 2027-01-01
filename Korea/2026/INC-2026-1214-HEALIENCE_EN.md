# [Incident Record] Healience Sunmaeul (ERP system)

> Summary: Possible leak of contact details etc. of current and former employees and vendor/partner contacts. Unauthorized access to the ERP system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-HEALIENCE |
| Target | Healience Sunmaeul (힐리언스 선마을) (ERP system) |
| Category | Domestic |
| Occurred | 12.11 |
| Disclosed | 12.14 |
| Type | Unauthorized ERP access |
| Damage | Possible leak of contact details etc. of current and former employees and vendor/partner contacts |
| Cause | Unauthorized access to the ERP system, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.11: Signs of unauthorized access to the ERP system were confirmed. [Reported]
- 12.14: The breach was announced in a website notice. Affected data stored on the server includes current and former employees' names, employee numbers, departments, hire/leave dates, emails and phone numbers, and vendor/partner and client contacts' names, emails and mobile numbers; no actual leak has been confirmed. [Reported]
- 12.15: It was reported that the infected server was isolated, a new server was built and data restored, and that the company reported to KISA and is investigating the cause with its maintenance company. [Reported]

## 2. Attack Techniques

- Signs of unauthorized access to the ERP system were confirmed, but the ERP vendor's name, time of initial intrusion, access path and whether ransomware was involved were not disclosed. [Reported] ([Dailysecu (데일리시큐), Healience Sunmaeul ERP system hacked… possible leak of employee and partner personal data (2026.12.15)](https://www.dailysecu.com/news/articleView.html?idxno=210240))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu listing

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review the ERP server's externally exposed ports, admin accounts and the maintenance company's remote access path.
- **Cause undisclosed:** To guard against payment request or account change emails impersonating vendors/partners and clients, share guidance that change requests must be reconfirmed through a separate channel.

## References

- Dailysecu, Healience Sunmaeul ERP system hacked… possible leak of employee and partner personal data (2026.12.15): https://www.dailysecu.com/news/articleView.html?idxno=210240

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
