# [Incident Record] Sevenelec (세븐일렉) (Health&U health service)

> Summary: Identity data (CI), health readings, counseling; guardians and ex-members included; scale undisclosed. Server entered with a stolen access key.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-SEVENELEC |
| Target | Sevenelec (세븐일렉) (Health&U health service) |
| Category | Domestic |
| Occurred | 12.10–12.20 |
| Disclosed | 12.31 |
| Type | Access key abuse |
| Damage | Identity data (CI), health readings, counseling; guardians and ex-members included; scale undisclosed |
| Cause | Server entered with a stolen access key |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.10–12.20: An outsider used a stolen access key to enter the server, list members and take data. [Reported]
- 12.23: The company found it, disabled the key and replaced passwords and signing keys. It reported to the PIPC and KISA. [Reported]
- Whether photos and counseling attachments leaked is under investigation. [Reported]

## 2. Attack Techniques

- The attacker entered with an access key. How the key was stolen is undisclosed. [Reported] ([Naeoe Economic TV, intrusion at Sevenelec Health&U (2027.1.1)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030079))
- Where we looked: Naeoe Economic TV, a tracking site.

## 3. Prevention Checkpoints

- **Access keys:** Replace long-lived keys with short-lived credentials and bind each to source IPs.
- **Health data:** Store counseling and health records apart from member identity data.

## References

- Naeoe Economic TV, intrusion at Sevenelec Health&U (2027.1.1): https://www.nbntv.co.kr/news/articleView.html?idxno=4030079

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
