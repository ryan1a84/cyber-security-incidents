# [Incident Record] KC (케이씨) (chip gas and chemical supply equipment)

> Summary: Name, birth date, employee number, login ID and password of staff and families; scale undisclosed. Outside intrusion infected business systems with ransomware.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-KC-TECH |
| Target | KC (케이씨) (chip gas and chemical supply equipment) |
| Category | Domestic |
| Occurred | 12.16 |
| Disclosed | 12.24 |
| Type | Ransomware |
| Damage | Name, birth date, employee number, login ID and password of staff and families; scale undisclosed |
| Cause | Outside intrusion infected business systems with ransomware |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.16 about 13:00: Business systems were infected with ransomware. [Official]
- 12.23 about 17:00: The personal data leak was noticed. KISA was told. [Official]
- 12.24: A notice was posted. Outside access is blocked, and all passwords will be reset on reopening. [Official]

## 2. Attack Techniques

- The ransomware family and intrusion path are undisclosed. Whether passwords were encrypted was not stated. [Official] ([KC notice on personal data leak (2026.12.24)](https://www.kct.co.kr/page/notice_privacy.html))
- Where we looked: KC notice, NBN TV.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check outside routes into business systems.
- **Login passwords:** Store only hashes and use MFA for outside access.
- **Leak check:** The leak was noticed seven days after infection. Review outbound logs from the start.

## References

- KC notice on personal data leak (2026.12.24): https://www.kct.co.kr/page/notice_privacy.html
- NBN TV, KC business systems infected with ransomware (2026.12.24): https://www.nbntv.co.kr/news/articleView.html?idxno=4029681

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
