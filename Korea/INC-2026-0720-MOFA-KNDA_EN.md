# [Incident Record] Ministry of Foreign Affairs (외교부) (Korea National Diplomatic Academy (국립외교원))

> Summary: Up to about 10,000 records, diplomats' names, emails, job titles, etc. Education system server taken over via a zero-day in server software and inadequate security settings.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0720-MOFA-KNDA |
| Target | Ministry of Foreign Affairs (Korea National Diplomatic Academy) |
| Category | Domestic |
| Occurred | 2025.4–2026.2 |
| Disclosed | 7.20 |
| Type | Zero-day |
| Damage | Up to about 10,000 records, diplomats' names, emails, job titles, etc. |
| Cause | Education system server taken over via a zero-day in server software and inadequate security settings |
| Impact Scale | Medium |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Education system server taken over via a zero-day in server software and inadequate security settings
- Server taken over in 2025.4–5, then accessed repeatedly until 2026.2 [Official]
- Discovered in early February after notification from a related agency; system urgently shut off [Official]
- Announced 7.20, five months after discovery; perpetrator not identified [Reported]

## 2. Attack Techniques

- The zero-day was in security server software from a Korean vendor, and the vendor was also unaware of it. [Reported] ([Dong-A Ilbo (동아일보), Personal details of intelligence officers posted overseas may also have been stolen (2026.7.21)](https://v.daum.net/v/1GltAWvmub?f=p))
- After intrusion the attacker used legitimate accounts and privileges, making detection by ordinary means difficult. [Official] ([Dong-A Ilbo, Personal details of intelligence officers posted overseas may also have been stolen (2026.7.21)](https://v.daum.net/v/1GltAWvmub?f=p))
- The server had been left out of the Ministry of Foreign Affairs' regular security inspections. [Reported] ([Dong-A Ilbo, Personal details of intelligence officers posted overseas may also have been stolen (2026.7.21)](https://v.daum.net/v/1GltAWvmub?f=p))
- It was discovered in February 2026 after notification from the National Intelligence Service, and data on retired staff had not been deleted and remained on the system. [Reported] ([Dong-A Ilbo, Personal details of intelligence officers posted overseas may also have been stolen (2026.7.21)](https://v.daum.net/v/1GltAWvmub?f=p))
- The leaked items also included encrypted passwords. [Reported] ([ZDNet Korea (지디넷코리아), Fallout from the Korea National Diplomatic Academy hack (2026.7.22)](https://zdnet.co.kr/view/?no=20260722145450))
- Intelligence authorities are investigating possible involvement of a North Korean hacking group. [Inferred] ([Dong-A Ilbo, Personal details of intelligence officers posted overseas may also have been stolen (2026.7.21)](https://v.daum.net/v/1GltAWvmub?f=p))

## 3. Prevention Checkpoints

- **Servers excluded from inspection:** Add the education system server that was left out of regular security inspections to the inspection scope.
- **Legitimate accounts:** Detect off-hours access and bulk queries by legitimate accounts as anomalous behavior.
- **Retired staff data:** Destroy the data on retired diplomats left in the education system.

## References

- Money Today (머니투데이), Ministry of Foreign Affairs website down for a time after DDoS attack (2026.4.17): https://www.mt.co.kr/politics/2026/04/17/2026041722111729219
- YTN, Ministry of Foreign Affairs website down for a time… DDoS attack (2026.4.18): https://www.ytn.co.kr/_ln/0101_202604180016162731
- Newsis (뉴시스), Russian hackers claim DDoS attacks on Korean government agencies including the Ministry of Foreign Affairs (2026.4.20): https://nwww.newsis.com/view/NISX20260420_0003598107
- Segye Ilbo (세계일보), Korea National Diplomatic Academy education system hacked for nine months (2026.7.20): https://www.segye.com/newsView/20260720518682
- Seoul Shinmun (서울신문), Data on all Korean diplomats stolen… up to 10,000 records leaked in Korea National Diplomatic Academy hack (2026.7.21): https://www.seoul.co.kr/news/newsView.php?id=20260721500178
- Dong-A Ilbo, Personal details of intelligence officers posted overseas may also have been stolen (2026.7.21): https://v.daum.net/v/1GltAWvmub?f=p
- ZDNet Korea, Fallout from the Korea National Diplomatic Academy hack (2026.7.22): https://zdnet.co.kr/view/?no=20260722145450

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 · 3.8 · 4.5
