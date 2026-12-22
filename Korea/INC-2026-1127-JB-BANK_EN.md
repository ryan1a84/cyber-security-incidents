# [Incident Record] Jeonbuk Bank (전북은행)

> Summary: 467 people (462 customers, 5 employees), account numbers and contact numbers. Attack from overseas IPs on the mobile web non-face-to-face product enrollment server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-JB-BANK |
| Target | Jeonbuk Bank |
| Category | Domestic |
| Occurred | 11.24 |
| Disclosed | 11.27 |
| Type | Web service intrusion |
| Damage | 467 people (462 customers, 5 employees), account numbers and contact numbers |
| Cause | Attack from overseas IPs on the mobile web non-face-to-face product enrollment server |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Attack from overseas IPs on the mobile web non-face-to-face product enrollment server
- 11.24: Attack from overseas IPs in the afternoon; IPs blocked within 20 minutes of detection [Reported]
- 11.25: Reported to the Financial Supervisory Service (FSS) and Financial Services Commission; 11.27: bank announcement [Reported]
- The bank presumes AI agents were used; not confirmed [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Financial News and Sports Hankook articles; search 'Jeonbuk Bank hacking non-face-to-face product enrollment vulnerability AI agent'; Korea Times article on the FSS's 28 IPs (Jeonbuk Bank not mentioned); MT 11.25 article (Korea Investment Savings Bank case); Nocut News 11.27 'Jeonbuk Bank also hacked… 467 leaked' (vulnerability not stated, described only as an attempt using AI agents); search: Jeonbuk Bank personal data leak non-face-to-face product enrollment cause vulnerability FSS

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking query permission validation on the non-face-to-face product enrollment server. (based on inferred path)
- **Overseas access:** Restrict requests from overseas IPs to the non-face-to-face product enrollment server.

## References

- Financial News (파이낸셜뉴스), Jeonbuk Bank leaks personal data of 467 customers and employees in AI hacking attack (2026.11.27): https://www.fnnews.com/news/202611271653094732
- Hankooki.com (한국아이닷컴) (Sports Hankook (스포츠한국)), Jeonbuk Bank non-face-to-face enrollment server hacked… data of 462 customers and 5 employees leaked (2026.11.27): https://www.hankooki.com/news/articleView.html?idxno=349577

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
