# [Incident Record] MatrixCloud (매트릭스클라우드) (contact center solution; clients incl. Dongwon F&B)

> Summary: About 24,000 phone numbers from 10 clients, incl. 5,168 at Dongwon F&B. SQL injection used to list call recording file names.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1226-MATRIXCLOUD |
| Target | MatrixCloud (매트릭스클라우드) (contact center solution; clients incl. Dongwon F&B) |
| Category | Domestic |
| Occurred | 12.25 |
| Disclosed | 12.26 |
| Type | Supply chain (vendor) |
| Damage | About 24,000 phone numbers from 10 clients, incl. 5,168 at Dongwon F&B |
| Cause | SQL injection used to list call recording file names |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.25, about 11:36: A list of voice-callback recording file names was taken. The names contained phone numbers. [Reported]
- The intrusion was reported to KISA on 12.26. DB access logs confirmed the leak on 12.27. [Reported]
- 12.28: Clients were told and a notice posted. Phone numbers, call IDs and call dates leaked. Recordings and consultation content did not. [Reported]
- Downstream: 5,168 phone numbers from the Dongwon F&B call center. [Reported]
- 12.29: The company said about 24,000 phone numbers leaked from 10 clients using voice callback. [Reported]
- Named clients: Dongwon F&B 5,168, Maeil Dairies 1,711, Ottogi 1,023, Ottogi Ramen 598, Paldo 225. Samyang Corp and Wadiz gave no count. [Reported]

## 2. Attack Techniques

- The attacker entered through a flaw in a web program on the server. The flaw type is undisclosed. [Reported] ([Daily Secu, Contact center vendor MatrixCloud hacked (2026.12.29)](https://www.dailysecu.com/news/articleView.html?idxno=210573))
- The company patched or stopped the program and changed DB passwords and admin credentials. [Reported] ([Naeoe Gyeongje TV, MatrixCloud breached via web flaw (2026.12.28)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029832))
- The attacker used SQL injection to query the list of recording file names in the database. [Reported] ([GlobalE, Wadiz support vendor hacked (2026.12.29)](https://www.globale.co.kr/news/articleView.html?idxno=42529))
- Where we looked: Daily Secu, Naeoe Gyeongje TV.

## 3. Prevention Checkpoints

- **File names:** Keep phone numbers and names out of recording and attachment file names.
- **Call center vendors:** Check that storage is split per client and that listing recordings needs authentication.

## References

- Daily Secu, Contact center vendor MatrixCloud hacked (2026.12.29): https://www.dailysecu.com/news/articleView.html?idxno=210573
- Naeoe Gyeongje TV, MatrixCloud breached via web flaw (2026.12.28): https://www.nbntv.co.kr/news/articleView.html?idxno=4029832
- Daily Secu, 5,168 Dongwon F&B phone numbers leaked (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210564
- GlobalE, Wadiz support vendor hacked (2026.12.29): https://www.globale.co.kr/news/articleView.html?idxno=42529
- ETNews, Paldo and Maeil Dairies customers also leaked (2026.12.29): https://www.etnews.com/20261229000350
- Safe Times, data leaks hit the food industry (2026.12.30): https://www.safetimes.co.kr/news/articleView.html?idxno=249080

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
