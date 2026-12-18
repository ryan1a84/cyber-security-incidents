# [Incident Record] Quantified ESG (퀀티파이드이에스지) (ESG report writing service)

> Summary: Member names, emails and member ID numbers, server access keys and DB passwords. Configuration data stolen via a server vulnerability, then admin privileges obtained.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-QESG |
| Target | Quantified ESG (ESG report writing service) |
| Category | Domestic |
| Occurred | 12.7 |
| Disclosed | 12.10 |
| Type | Web vulnerability (configuration data theft) |
| Damage | Member names, emails and member ID numbers, server access keys and DB passwords |
| Cause | Configuration data stolen via a server vulnerability, then admin privileges obtained |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.7: The attacker exploited a security vulnerability in the service server to extract server configuration data, and the company first noticed anomalies that night. [Reported]
- 12.8: Between 10 a.m. and 12 noon, the attacker illegitimately obtained admin privileges and queried the member list. [Reported]
- 12.10: Through an apology on its website and individual emails, the company announced the leak of names, emails and member ID numbers, and said it had confirmed the theft of server access keys, DB passwords and external integration keys and replaced them all. It did not disclose the number of affected members and reported to KISA and the PIPC. [Reported]

## 2. Attack Techniques

- The attacker exploited a security vulnerability in the service server to steal server configuration data; details of the vulnerability were not disclosed. [Reported] ([Dailysecu (데일리시큐), Corporate ESG report writing platform hacked… Quantified ESG leaks personal data (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210193))
- Using the stolen configuration data, the attacker obtained admin privileges and queried the member list; the account the attacker created was blocked. [Reported] ([Dailysecu, Corporate ESG report writing platform hacked… Quantified ESG leaks personal data (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210193))
- The article pointed out that the attacker obtained admin privileges while the company was investigating and blocking after noticing anomalies. [Reported] ([Dailysecu, Corporate ESG report writing platform hacked… Quantified ESG leaks personal data (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210193))

## 3. Prevention Checkpoints

- **Configuration data exposure:** Move server access keys, DB passwords and integration keys out of configuration files into a secrets management service, and check that there is no path through which configuration files can be read over the web.
- **Initial response:** Have a playbook that, once anomalies are caught, rotates keys first, in parallel with the investigation, and blocks admin account creation.
- **Customer data:** Separately review access logs for the storage holding internal ESG materials uploaded by client companies, and inform clients whether they were affected.

## References

- Dailysecu, Corporate ESG report writing platform hacked… Quantified ESG leaks personal data (2026.12.11): https://www.dailysecu.com/news/articleView.html?idxno=210193

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
