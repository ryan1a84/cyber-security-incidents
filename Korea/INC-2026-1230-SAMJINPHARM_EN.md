# [Incident Record] Samjin Pharmaceutical (삼진제약) (web service)

> Summary: Names and email addresses possibly leaked; leak and scale under investigation. Unauthorized DB access by SQL injection.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1230-SAMJINPHARM |
| Target | Samjin Pharmaceutical (삼진제약) (web service) |
| Category | Domestic |
| Occurred | 12.27 |
| Disclosed | 12.30 |
| Type | Web flaw |
| Damage | Names and email addresses possibly leaked; leak and scale under investigation |
| Cause | Unauthorized DB access by SQL injection |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.27, about 14:00: An outside attacker reached the database through a web service flaw. [Reported]
- The attack IP was blocked and authorities were notified. Whether data left is still being checked. [Reported]
- It follows incidents at Daewoong, Hanmi and GC Biopharma within a month. No link between them is confirmed. [Reported]

## 2. Attack Techniques

- The attack used SQL injection. The vulnerable page or input is undisclosed. [Reported] ([NewDaily, Samjin Pharmaceutical also breached (2026.12.30)](https://biz.newdaily.co.kr/site/data/html/2026/12/30/2026123050423.html))
- Where we looked: NewDaily, a tracking site. The company notice itself was not read.

## 3. Prevention Checkpoints

- **Input:** Use parameterized queries on inquiry and search pages.
- **WAF:** Check whether the WAF only detects, and set SQL injection rules to block.

## References

- NewDaily, Samjin Pharmaceutical also breached (2026.12.30): https://biz.newdaily.co.kr/site/data/html/2026/12/30/2026123050423.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
