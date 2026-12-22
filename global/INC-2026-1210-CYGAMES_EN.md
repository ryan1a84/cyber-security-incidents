# [Incident Record] Cygames (5 titles incl. Umamusume, Japan)

> Summary: Some game usage data. Breach of a management server at the server operator (NHN Techorus).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-CYGAMES |
| Target | Cygames (5 titles incl. Umamusume, Japan) |
| Category | Overseas Game Company |
| Occurred | 12.7 |
| Disclosed | 12.10 |
| Type | - |
| Damage | Some game usage data |
| Cause | Breach of a management server at the server operator (NHN Techorus) |
| Impact Scale | - |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Emergency maintenance of 5 titles due to a breach of a management server at the server operator (NHN Techorus) [Official]
- On December 7, 5 titles including Umamusume and Granblue Fantasy went into maintenance, and on December 8 an additional intrusion path was confirmed.
- Some game usage data leaked; it said names, addresses, phone numbers and emails were not affected.
- It moved to AWS and reported to the police.
- When the MSP entrusted with server operations is breached, several titles can stop at once. This applies equally to Korean game companies [Inferred].

## 2. Attack Techniques

- The breach occurred at 18:05 on December 6, and the response started at 13:19 on December 7. [Official] ([NHN Techorus, Unauthorized access to data center management server, reports 1–3 (2026.12.7–12.11)](https://nhn-techorus.com/support/detail/QsLiJWT9))
- The breached point was a data center management server used to connect for monitoring and maintaining customer servers. [Reported] ([issoh tech blog, Summary of NHN Techorus unauthorized access (2026.12)](https://www.issoh.co.jp/tech/details/21257/))
- In report 2 on December 8, an intrusion path different from the initial one was additionally confirmed in some customer environments. [Official] ([NHN Techorus, Unauthorized access report 2 (2026.12.8)](https://nhn-techorus.com/support/detail/QsLiJWT9))
- In an MMDS notice, it said an outsider exploited a vulnerability in the management server to take admin privileges. [Official] ([TechnoEdge, NHN Techorus MMDS personal data and DKIM key leak concerns (2026.12.10)](https://www.techno-edge.net/article/2026/12/10/5969.html))
- Some customers' system environment information and authentication information (credentials) leaked, and malicious programs were removed. [Official] ([NHN Techorus, Unauthorized access report 3 (2026.12.11)](https://nhn-techorus.com/support/detail/QsLiJWT9))
- In the mail delivery service MMDS, the DKIM signing private key and sending logs may also have leaked. [Official] ([TechnoEdge, NHN Techorus MMDS personal data and DKIM key leak concerns (2026.12.10)](https://www.techno-edge.net/article/2026/12/10/5969.html))

## 3. Prevention Checkpoints

- **MSP management servers:** Group and isolate the accounts and access paths coming from the operator's management servers.
- **MSP access logs:** Monitor connections originating from the operator's management servers separately in your own logs.
- **MSP credentials:** Rotate all authentication information handed over as soon as the operator notifies an incident.

## References

- Cygames, Notice of unauthorized server access (2026.12.10): https://www.cygames.co.jp/news/id-25214/
- NHN Techorus, Unauthorized access to data center management server, reports 1–3 (2026.12.7–12.11): https://nhn-techorus.com/support/detail/QsLiJWT9
- issoh tech blog, Summary of NHN Techorus unauthorized access (2026.12): https://www.issoh.co.jp/tech/details/21257/
- TechnoEdge, NHN Techorus MMDS personal data and DKIM key leak concerns (2026.12.10): https://www.techno-edge.net/article/2026/12/10/5969.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
