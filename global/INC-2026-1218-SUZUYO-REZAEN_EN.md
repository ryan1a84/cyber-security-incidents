# [Incident Record] Suzuyo Shinwart (booking system Rezaen, used by the Care Work Foundation, Japan)

> Summary: Care training applicants' data; 992 people confirmed in the health ministry program. Unauthorized access to the Rezaen booking system, method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-SUZUYO-REZAEN |
| Target | Suzuyo Shinwart (booking system Rezaen, used by the Care Work Foundation, Japan) |
| Category | Overseas |
| Occurred | 12.14 detected |
| Disclosed | 12.18 |
| Type | Supply chain |
| Damage | Care training applicants' data; 992 people confirmed in the health ministry program |
| Cause | Unauthorized access to the Rezaen booking system, method undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The company maintaining the Rezaen booking system confirmed unauthorized access on December 14, and the system has been down since that day. [Official]
- The Care Work Foundation used it for training applications, and names, emails and phone numbers of 992 applicants to a ministry-commissioned course are confirmed leaked. No payment data or My Number was collected. [Official]
- Ibaraki and other prefectures that commissioned training from the foundation also announced possible leaks. [Official]
- Yamaguchi Prefecture (12.24, about 600 records) and Niigata City (12.25, 2 seminar applicants) followed. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([MHLW notice on care employment manager training applicants' data leak (2026.12)](https://www.mhlw.go.jp/stf/newpage_78151.html))
- Where we looked: MHLW notice, Ibaraki Prefecture notice (title).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Organizations using booking services should obtain and review admin login and export logs.
- **Map subcontractors:** Name every company that actually stores data in the contract when outsourcing public programs.
- **Delete old applications:** Do not carry finished training applications into the next fiscal year.

## References

- MHLW notice on care employment manager training applicants' data leak (2026.12.18): https://www.mhlw.go.jp/stf/newpage_78151.html
- Ibaraki Prefecture notice on possible leak from the Rezaen application system (2026.12): https://www.pref.ibaraki.jp/hokenfukushi/chofuku/choju/kansa261216.html
- Nextlabs, list of organizations that disclosed leaks in 2026 (2026.12): https://nextlabs.jp/insights/security-log/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
