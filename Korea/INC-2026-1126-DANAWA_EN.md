# [Incident Record] Connectwave (Danawa)

> Summary: Members' names, IDs and phone numbers leaked; service down for several days. Illegal external access, intrusion path and method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1126-DANAWA |
| Target | Connectwave (커넥트웨이브) (Danawa (다나와)) |
| Category | Domestic |
| Occurred | 11.25 |
| Disclosed | 11.26 |
| Type | Web service intrusion |
| Damage | Members' names, IDs and phone numbers leaked; service down for several days |
| Cause | Illegal external access, intrusion path and method undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Illegal external access, intrusion path and method undisclosed
- 11.25 breach confirmed; at 2 a.m. on the 26th systems were isolated and service stopped [Reported]
- 11.28 apology; leak of names, IDs, mobile numbers and phone numbers confirmed [Official]
- 11.29 price comparison partially resumed; further investigation into orders, vendor/partner settlement accounts, etc. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: ZDNet Korea, Danawa outage shows signs of dragging on (2026.11.27) — intrusion method/path undisclosed, link to ransomware unconfirmed; search '다나와 해킹 원인 침입 경로 랜섬웨어'; search '다나와 개인정보 유출 조사 결과'; English ransomware claim search — no results related to Danawa/Connectwave; search: 다나와 해킹 커넥트웨이브 경위 원인 랜섬웨어 정산계좌; search: 다나와 개인정보 유출 해킹 12월 후속 침입

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing web services that reach the member DB and admin account access paths.

## References

- ZDNet Korea (지디넷코리아), Danawa "Leak of some member data confirmed"… a carbon copy of the Yes24 case? (2026.11.28): https://zdnet.co.kr/view/?no=20261128050855
- Dailysecu (데일리시큐), Danawa hack: leak of some members' names, IDs and phone numbers confirmed (2026.11.29): https://www.dailysecu.com/news/articleView.html?idxno=209832
- ZDNet Korea, Danawa outage shows signs of dragging on… 'cyber resilience' in focus (2026.11.27): https://zdnet.co.kr/view?no=20261127184035

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
