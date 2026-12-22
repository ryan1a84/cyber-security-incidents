# [Incident Record] Hanpass (overseas remittance / Hanpass Mobile)

> Summary: Original certificates, MVNO subscribers' names, nationalities, addresses, etc. An external attacker gained unauthorized access via API and queried customer data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1103-HANPASS |
| Target | Hanpass (한패스) (overseas remittance / Hanpass Mobile (한패스모바일)) |
| Category | Domestic |
| Occurred | 11.1 |
| Disclosed | 11.3 |
| Type | Unauthorized API access |
| Damage | Original certificates, MVNO subscribers' names, nationalities, addresses, etc. |
| Cause | An external attacker gained unauthorized access via API and queried customer data |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.1: Around 4:38 a.m., an external attacker began unauthorized access via API; around 10 a.m. the company recognized the abnormal access from its security monitoring provider's report and blocked it. [Reported]
- 11.3: The company posted a personal data leak notice and apology on its website. It said original issued certificates such as income certificates and certificates of alien registration, and Hanpass Mobile subscribers' names, nationalities, phone numbers, payment information and addresses were leaked. [Official]
- 11.6: Asia Economy reported that the number of affected customers and access count had not yet been disclosed, and that the company had reported to the PIPC and KISA and was under investigation with the FSS. [Reported]

## 2. Attack Techniques

- An external attacker attempted unauthorized access via API, and signs of some customer data leaking were confirmed. [Official] ([Asia Economy (아시아경제), [Listed Companies at a Crossroads] Hanpass ① Customer Data Leaked in Hack (2026.11.6)](https://view.asiae.co.kr/en/article/2026110607313958828))
- It took more than 5 hours from the start of the attack (4:38 a.m.) to the internal report (10 a.m.), and blocking began on the security monitoring provider's report. [Reported] ([Asia Economy, [Listed Companies at a Crossroads] Hanpass ① Customer Data Leaked in Hack (2026.11.6)](https://view.asiae.co.kr/en/article/2026110607313958828))
- The company said it strengthened API key authentication as a follow-up measure. [Official] ([Asia Economy, [Listed Companies at a Crossroads] Hanpass ① Customer Data Leaked in Hack (2026.11.6)](https://view.asiae.co.kr/en/article/2026110607313958828))

## 3. Prevention Checkpoints

- **Certificate/subscriber lookup APIs:** Bind calls to the user session so an API key alone is not enough, verify on the server that the resource belongs to the user, and revoke and reissue keys that may have been exposed. (based on inferred path)
- **Detect abnormal overnight calls:** Put volume-based automatic blocking on original certificate downloads and bulk queries so they are cut off before the monitoring report.
- **Storage of original certificates:** Shorten the retention period for issued original certificates and move them to a separate encrypted store.

## References

- Asia Economy, [Listed Companies at a Crossroads] Hanpass ① Customer Data Leaked in Hack... Security Investment Pledge Rings Hollow (2026.11.6): https://view.asiae.co.kr/en/article/2026110607313958828

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
