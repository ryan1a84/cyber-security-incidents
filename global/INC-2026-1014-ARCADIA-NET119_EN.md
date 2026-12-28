# [Incident Record] Arcadia (NET119 emergency calls and SpeeCAN RAIDEN alerts; Kamakura and others, Japan)

> Summary: Estimated 3,136,000 emails and 105,000 phones; up to about 13,000 NET119 records. A server configuration flaw let integration credentials be stolen.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1014-ARCADIA-NET119 |
| Target | Arcadia (NET119 emergency calls and SpeeCAN RAIDEN alerts; Kamakura and others, Japan) |
| Category | Overseas |
| Occurred | 10.11 |
| Disclosed | 10.14 |
| Type | Supply chain |
| Damage | Estimated 3,136,000 emails and 105,000 phones; up to about 13,000 NET119 records |
| Cause | A server configuration flaw let integration credentials be stolen |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 10.11: Anomalies were found in the RAIDEN alert service. Traces also appeared in NET119 and 119RAIDEN on 10.14. [Official]
- 10.13 01:17–07:16: About 1.42 million phishing emails were sent through the service. [Official]
- NET119 is an emergency call service for people with hearing or speech difficulties. Kamakura reported 38 people possibly affected. Date and Aizu fire departments also posted notices. [Official]

## 2. Attack Techniques

- The attacker used a configuration flaw on the vendor server to steal integration credentials, then logged in and viewed internal data. [Official] ([Kamakura City, NET119 investigation results (2026.12.4)](https://www.city.kamakura.kanagawa.jp/kisya/data/2026/261204.html))
- On 10.22–10.23 more emails were sent using a leaked mail API account and a URL parsing flaw. [Official] ([Arcadia, notices on unauthorized access to its services (2026.10–11)](https://raiden.site.ktaiwork.jp/archives/4597))
- Where we looked: Kamakura and Arcadia notices. Date and Aizu notices were seen by title only.

## 3. Prevention Checkpoints

- **Integration credentials:** After a breach, reissue every key including mail API keys.
- **Emergency call data:** Delete old and test call records after a set period.

## References

- Kamakura City, NET119 investigation results (2026.12.4): https://www.city.kamakura.kanagawa.jp/kisya/data/2026/261204.html
- Arcadia, notices on unauthorized access to its services (2026.10–11): https://raiden.site.ktaiwork.jp/archives/4597

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
