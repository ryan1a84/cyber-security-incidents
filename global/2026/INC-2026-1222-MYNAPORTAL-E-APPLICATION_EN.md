# [Incident Record] Digital Agency (e-application systems linked to Mynaportal, Japan)

> Summary: Possible leak of ~300,000 people, incl. ~9,000 My Numbers, ~11,000 accounts. Unauthorized access to e-application and company-setup services, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-MYNAPORTAL-E-APPLICATION |
| Target | Digital Agency (e-application systems linked to Mynaportal, Japan) |
| Category | Overseas |
| Occurred | 12.19 detected |
| Disclosed | 12.22 |
| Type | Data leak |
| Damage | Possible leak of ~300,000 people, incl. ~9,000 My Numbers, ~11,000 accounts |
| Cause | Unauthorized access to e-application and company-setup services, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- On December 19 the Digital Agency detected multiple errors in the application system, confirmed unauthorized access and suspended the services the same day. [Official]
- About 300,000 names and addresses may have leaked, including My Numbers for about 9,000 people and account numbers for about 11,000. The data mostly comes from applications interrupted before completion. [Official]
- The unauthorized access was first made public at the digital minister's press conference on December 22, with recovery targeted for early January 2027. [Reported]
- Knock-on effect: Online moving and passport applications in municipalities such as Fukaya City are suspended. [Official]
- 12.28: Izumi City and Gotsu City also announced possible leaks of residents' applications. Their counts are part of the national total of about 300,000 and under review. [Reported]

## 2. Attack Techniques

- The municipal e-application system (Pittari Service) and the company-setup one-stop service, both reached through Mynaportal, were accessed from outside. The agency says other back-end systems are normal. [Official] ([Digital Agency, notice on unauthorized access to Mynaportal e-application systems (2026.12)](https://www.digital.go.jp/press/20261225_01))
- The intrusion method and vulnerability type are undisclosed. [Official] ([Digital Agency, notice on unauthorized access to Mynaportal e-application systems (2026.12)](https://www.digital.go.jp/press/20261225_01))
- Where we looked: Digital Agency notice, piyolog, ITmedia.

## 3. Prevention Checkpoints

- **Cause undisclosed:** When the path is disclosed, check municipal e-application APIs with the same structure first.
- **Incomplete applications:** Delete abandoned applications after a short period and encrypt My Numbers and account numbers separately.

## References

- Digital Agency, notice on unauthorized access to Mynaportal e-application systems (2026.12.25): https://www.digital.go.jp/press/20261225_01
- piyolog, summary of unauthorized access to Mynaportal-related systems (2026.12.22): https://piyolog.hatenadiary.jp/entry/2026/12/22/215554
- Fukaya City, notice on the Mynaportal application system (2026.12.25): https://www.city.fukaya.saitama.jp/topics/21160.html
- Leak tracker, Izumi City MyNa Portal applications (2026.12.28): https://jouhourouei.clipmaster.jp/cases/c18ac346c755fabb
- Leak tracker, Gotsu City MyNa Portal applications (2026.12.28): https://jouhourouei.clipmaster.jp/cases/5691a789b38d7b61

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
