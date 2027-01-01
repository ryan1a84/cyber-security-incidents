# [Incident Record] Taiwan Ministry of Digital Affairs (MyData personal data platform, Taiwan)

> Summary: Household registration data of 458,986 households, about 4.6% of all. Identity check bypassed through a flawed program; records pulled by API.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-TAIWAN-MYDATA |
| Target | Taiwan Ministry of Digital Affairs (MyData personal data platform, Taiwan) |
| Category | Overseas |
| Occurred | Early 11 |
| Disclosed | 12.29 |
| Type | Data leak |
| Damage | Household registration data of 458,986 households, about 4.6% of all |
| Cause | Identity check bypassed through a flawed program; records pulled by API |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- From early November, the attacker took small amounts of household data several times a day. [Reported]
- 12.16, 16:20: Staff saw a usage spike and filed a Level 3 incident within an hour. The public was told 13 days later, on 12.29. [Reported]
- No financial data, phone numbers or emails are included. A lookup page opened on 12.30. [Reported]

## 2. Attack Techniques

- The attacker used AI tools and a San Jose, US IP to bypass MyData identity checks, then pulled records through the API to the Interior Ministry's household database. [Reported] ([Storm Media, MyData household data of 458,986 homes suspected leaked (2026.12.29)](https://www.storm.mg/article/11195685))
- The outsourced identity program went live in July. Source checks before launch and tests in September and November missed the flaw. [Reported] ([Liberty Times, MyData household data suspected leaked (2026.12.29)](https://ec.ltn.com.tw/article/breakingnews/5687024))
- The ministry says neither MyData nor the household system itself was breached. [Reported] ([Storm Media, MyData household data of 458,986 homes suspected leaked (2026.12.29)](https://www.storm.mg/article/11195685))
- Where we looked: Storm Media, Liberty Times. The ministry's own release was not read.

## 3. Prevention Checkpoints

- **Low and slow:** Alert on totals over several days, not only per day.
- **Linked APIs:** The data provider should verify the identity result again.

## References

- Storm Media, MyData household data of 458,986 homes suspected leaked (2026.12.29): https://www.storm.mg/article/11195685
- Liberty Times, MyData household data suspected leaked (2026.12.29): https://ec.ltn.com.tw/article/breakingnews/5687024
- Storm Media, Taiwan Data Breach Exposes 458,986 Households (2026.12.30): https://world.storm.mg/articles/1195952

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
