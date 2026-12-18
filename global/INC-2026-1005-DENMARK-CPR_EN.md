# [Incident Record] Danish Central Person Register (CPR) (Denmark)

> Summary: Names, addresses and CPR numbers of about 8.8 million people queried. Abuse of access held by a private company granted lookup rights.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1005-DENMARK-CPR |
| Target | Danish Central Person Register (CPR) (Denmark) |
| Category | Overseas |
| Occurred | September |
| Disclosed | 10.5 |
| Type | Data leak |
| Damage | Names, addresses and CPR numbers of about 8.8 million people queried |
| Cause | Abuse of access held by a private company granted lookup rights; bulk automated queries |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Denmark's Ministry of Digital Affairs announced on October 5 that data of about 8.8 million people (living, deceased and emigrated) in the CPR register had been queried without authorization [Official].
- Names, addresses and CPR numbers were included; for people registered with name and address protection, names and addresses were not exposed [Official].
- Staff at the register's managing agency found anomalous queries on October 2 and cut off the company's access; police are investigating [Reported].

## 2. Attack Techniques

- The attacker abused CPR lookup rights legitimately granted to a small Danish private company. [Official] ([The Hacker News, Denmark Says Attackers Accessed CPR Data for 8.8 Million People via Company Account (2026.10.6)](https://thehackernews.com/2026/10/denmark-says-attackers-accessed-cpr.html))
- For about 10 days in September, bulk automated queries searching for valid CPR numbers continued. [Official] ([The Hacker News, Denmark Says Attackers Accessed CPR Data for 8.8 Million People via Company Account (2026.10.6)](https://thehackernews.com/2026/10/denmark-says-attackers-accessed-cpr.html))
- How the attacker got into the company's systems or account was not disclosed. The minister admitted the alarm should have gone off earlier. [Reported] ([The Hacker News, Denmark Says Attackers Accessed CPR Data for 8.8 Million People via Company Account (2026.10.6)](https://thehackernews.com/2026/10/denmark-says-attackers-accessed-cpr.html))

## 3. Prevention Checkpoints

- **Companies with lookup rights:** Require MFA and access IP restrictions on external companies' lookup accounts. (based on inferred path)
- **Bulk query detection:** Set a baseline of normal query volume per company and stop automatically when it spikes.
- **Scope of rights:** Allow only the query count and fields needed for the company's work.

## References

- The Copenhagen Post, CPR data breach exposes personal details of 8.8 million people in Denmark (2026.10.5): https://cphpost.dk/2026-10-05/life-in-denmark/cpr-data-breach-exposes-personal-details-of-8-8-million-people-in-denmark/
- The Hacker News, Denmark Says Attackers Accessed CPR Data for 8.8 Million People via Company Account (2026.10.6): https://thehackernews.com/2026/10/denmark-says-attackers-accessed-cpr.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
