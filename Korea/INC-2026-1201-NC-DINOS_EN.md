# [Incident Record] NC Dinos (NC다이노스)

> Summary: Undisclosed, including CI/DI. Leak of a website service access key.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1201-NC-DINOS |
| Target | NC Dinos |
| Category | Domestic Game |
| Occurred | 11.29 |
| Disclosed | 12.1 |
| Type | - |
| Damage | Undisclosed, including CI/DI |
| Cause | Leak of a website service access key |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- In section 3.8 of the report, this is summarized together under the 'NC Dinos / Dark Eden (다크에덴)' entry.
- NC Dinos (occurred November 29, confirmed December 1): One website service access key was leaked, and member information including CI/DI was accessed [Official]. It appears that a single long-lived static key could read the entire member DB [Inferred].

## 2. Attack Techniques

- The club blocked the leaked access key and the illegal access IPs and reported to KISA and the PIPC. [Official] ([Herald Corporation (헤럴드경제) (English), NC Dinos personal data leak (2026.12.3)](https://biz.heraldcorp.com/article/10957406))
- It said member passwords were stored with one-way encryption (hashing). [Official] ([Herald Corporation (English), NC Dinos personal data leak (2026.12.3)](https://biz.heraldcorp.com/article/10957406))
- How the key was first exposed is under investigation and has not been disclosed. [Reported] ([CyberDelegate, NC Dinos website breach after access key leak (2026.12.3)](https://www.cyberdelegate.com/nc-dinos-website-breach-exposes-fan-data-after-access-key-leak/))

## 3. Prevention Checkpoints

- **Static keys:** Rotate website access keys on a short cycle and bind them to the IPs that use them.
- **Key permissions:** Narrow scope so that a single key cannot read the entire member DB. (based on inferred path)
- **CI/DI storage:** Re-examine whether CI/DI really needs to be kept in the website member DB.

## References

- IT Daily (아이티데일리), NC Dinos access key (2026.12.3): https://www.itdaily.kr/news/articleView.html?idxno=243436
- Herald Corporation (English), NC Dinos personal data leak (2026.12.3): https://biz.heraldcorp.com/article/10957406
- CyberDelegate, NC Dinos website breach after access key leak (2026.12.3): https://www.cyberdelegate.com/nc-dinos-website-breach-exposes-fan-data-after-access-key-leak/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
