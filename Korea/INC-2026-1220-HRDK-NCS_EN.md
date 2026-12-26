# [Incident Record] HRD Korea (한국산업인력공단) (NCS and Job Competency Bank websites)

> Summary: 80,839 customers; up to 9 items incl. ID, name, date of birth, address and phone. External access to the NCS and Job Competency Bank websites without normal authentication.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1220-HRDK-NCS |
| Target | HRD Korea (한국산업인력공단) (NCS and Job Competency Bank websites) |
| Category | Domestic |
| Occurred | 11.14, 11.23 (12.18 detected) |
| Disclosed | 12.20 |
| Type | External access bypassing authentication |
| Damage | 80,839 customers; up to 9 items incl. ID, name, date of birth, address, phone |
| Cause | External access to personal data without normal authentication |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- 11.14 and 11.23: Two hacking attacks took place, according to labor ministry data submitted to the National Assembly. They were noticed about a month later. [Reported]
- 12.18 around 09:42: On the National Competency Standards (NCS) and Job Competency Bank websites, the agency found signs that an outside attacker had reached customer data without normal authentication. [Reported]
- 12.18: It blocked the attacker's IP and abnormal access paths and set up an emergency response team. It is investigating with the Ministry of Employment and Labor and other agencies. [Reported]
- 12.20: It notified all affected customers by text and email and posted a notice on its website. For 80,839 people, 3 to 9 of these items leaked: ID, name, gender, date of birth, email, address, phone, mobile and job title. Unique identifiers such as resident ID numbers and sensitive data were not included, it said. [Reported]
- The same week KHNP also lost employee data through a web authentication flaw (INC-2026-1220-KHNP). Whether the attacker or method is the same has not been confirmed. [Reported]

## 2. Attack Techniques

- An outside attacker reached customer data without going through normal authentication. Which authentication function was bypassed and the flaw type were not disclosed. [Reported] ([Dailysecu, 한수원 1만7천명·산업인력공단 8만명 개인정보 유출…공공기관 해킹 잇따라 (2026.12.21)](https://www.dailysecu.com/news/articleView.html?idxno=210385))
- Where we looked: Dailysecu, Newsis and NBN TV reports. The agency's notice itself was not obtained.

## 3. Prevention Checkpoints

- **Website authentication:** Have the server re-check login and ownership on every request that returns personal data.
- **Bulk lookups:** Block and alert at once on requests from one source that pull many members' data in a row.

## References

- Dailysecu (데일리시큐), 한수원 1만7천명·산업인력공단 8만명 개인정보 유출…공공기관 해킹 잇따라 (2026.12.21): https://www.dailysecu.com/news/articleView.html?idxno=210385
- Newsis, 430,000 people's data leaked at labor ministry bodies over four years (2026.12.27): https://www.newsis.com/view/NISX20261224_0003922645
- NBN TV, HRD Korea breach leaks data of 80,839 people (2026.12.26): https://www.nbntv.co.kr/news/articleView.html?idxno=4029743

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
