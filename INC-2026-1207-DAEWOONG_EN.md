# [Incident Record] Daewoong Group (대웅그룹)

> Summary: Possible leak of employee and business partner data, scale undisclosed. Unauthorized access to some IT systems and web servers, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-DAEWOONG |
| Target | Daewoong Group |
| Category | Domestic |
| Occurred | 11.30 |
| Disclosed | 12.7 |
| Type | Unauthorized access |
| Damage | Possible leak of employee and business partner data, scale undisclosed |
| Cause | Unauthorized access to some IT systems and web servers, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Unauthorized access to some IT systems and web servers, path undisclosed
- 11.30 unauthorized access detected, 12.3 possible leak confirmed [Reported]
- Some systems isolated from the network, intrusion path blocked, investigation by an external specialist firm [Official]
- 12.7 text messages to employees and business partners warning of impersonation and remittance fraud [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: My Daily (마이데일리) and Dailian (데일리안) originals (intrusion path/technique not stated; only added the held items that affected systems stored account IDs, permission history, access IPs, and some hashed passwords); search: Daewoong Group hacking ransomware web server; search: Daewoong Pharmaceutical IT network unauthorized access cause; search: Daewoong Group hacking intrusion path investigation results; search: Daewoong Pharmaceutical hacking web server password hash leak December; search: Daewoong hacking impersonation text employees business partners IT breach cause ransomware or not

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the access paths from external web servers to internal IT systems.
- **Partner remittances:** Re-verify business partner account change requests by phone.

## References

- My Daily, Daewoong Group: signs of employee and business partner personal data leak… actual leak under investigation (2026.12.7): https://www.mydaily.co.kr/page/view/2026120718111578292
- Dailian, Daewoong Group investigating whether 'personal data leaked' in unauthorized IT network access (2026.12.7): https://www.dailian.co.kr/news/view/1724148/%EB%8C%80%EC%9B%85%EA%B7%B8%EB%A3%B9-%EC%A0%84%EC%82%B0%EB%A7%9D-%EB%AC%B4%EB%8B%A8-%EC%A0%91%EC%86%8D-%EA%B0%9C%EC%9D%B8%EC%A0%95%EB%B3%B4-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
