# [Incident Record] MatrixCloud (매트릭스클라우드) (contact center solution; clients incl. Dongwon F&B)

> Summary: 5,168 Dongwon F&B customer phone numbers; other clients undisclosed. Web program flaw let the attacker list call recording file names.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1226-MATRIXCLOUD |
| Target | MatrixCloud (매트릭스클라우드) (contact center solution; clients incl. Dongwon F&B) |
| Category | Domestic |
| Occurred | 12.25 |
| Disclosed | 12.26 |
| Type | Supply chain (vendor) |
| Damage | 5,168 Dongwon F&B customer phone numbers; other clients undisclosed |
| Cause | Web program flaw let the attacker list call recording file names |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.25, about 11:36: A list of voice-callback recording file names was taken. The names contained phone numbers. [Reported]
- The intrusion was reported to KISA on 12.26. DB access logs confirmed the leak on 12.27. [Reported]
- 12.28: Clients were told and a notice posted. Phone numbers, call IDs and call dates leaked. Recordings and consultation content did not. [Reported]
- Downstream: 5,168 phone numbers from the Dongwon F&B call center. The total number of clients hit is undisclosed. [Reported]

## 2. Attack Techniques

- The attacker entered through a flaw in a web program on the server. The flaw type is undisclosed. [Reported] ([Daily Secu, Contact center vendor MatrixCloud hacked (2026.12.29)](https://www.dailysecu.com/news/articleView.html?idxno=210573))
- The company patched or stopped the program and changed DB passwords and admin credentials. [Reported] ([Naeoe Gyeongje TV, MatrixCloud breached via web flaw (2026.12.28)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029832))
- Where we looked: Daily Secu, Naeoe Gyeongje TV.

## 3. Prevention Checkpoints

- **File names:** Keep phone numbers and names out of recording and attachment file names.
- **Call center vendors:** Check that storage is split per client and that listing recordings needs authentication.

## References

- Daily Secu, Contact center vendor MatrixCloud hacked (2026.12.29): https://www.dailysecu.com/news/articleView.html?idxno=210573
- Naeoe Gyeongje TV, MatrixCloud breached via web flaw (2026.12.28): https://www.nbntv.co.kr/news/articleView.html?idxno=4029832
- Daily Secu, 5,168 Dongwon F&B phone numbers leaked (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210564

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
