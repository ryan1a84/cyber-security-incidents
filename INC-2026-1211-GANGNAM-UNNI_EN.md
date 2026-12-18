# [Incident Record] Gangnam Unni (강남언니) (additional leak)

> Summary: Undisclosed. Same API abuse type as the September incident.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-GANGNAM-UNNI |
| Target | Gangnam Unni (additional leak) |
| Category | Domestic |
| Occurred | July |
| Disclosed | 12.11 |
| Type | Abnormal external access |
| Damage | Undisclosed |
| Cause | Same API abuse type as the September incident |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Data was also leaked in July in the same way as the September incident (abuse of the consultation record lookup API). This came to light during the PIPC investigation and was announced on December 11 [Official].
- At the time of the first incident, past access records for the same path appear not to have been traced back far enough [Inferred].

### Downstream/chain impact and follow-up notices

- 9.7: Healingpaper (힐링페이퍼) announced that abnormal access to the consultation history lookup API on 9.4 leaked contact details, consultations, procedure photos and payment history of 219,665 people (about 160,000 in Korea, about 48,000 in Japan, etc.), and that there was a retry through another path on 9.5. [Official]

## 2. Attack Techniques

- The date, scale, items and specific method of the July incident were not disclosed in the notice. [Reported] ([Asia Today (아시아투데이), Gangnam Unni additional leak (2026.12.11)](https://www.asiatoday.co.kr/kn/view.php?key=20261211010004679))
- As follow-up measures, it changed login and API call authentication to multi-step and rebuilt its authorization check logic. [Official] ([Gangnam Unni second statement (2026.9.8, revised 11.24)](https://unni.app/discovery/site/second-statement-260908))
- It said it had enhanced real-time anomaly monitoring to catch retry attacks of the same type. [Official] ([Gangnam Unni second statement (2026.9.8, revised 11.24)](https://unni.app/discovery/site/second-statement-260908))
- Additional leakage from the same incident was confirmed during the authorities' investigation, and on November 24 the total was revised to 291,942 people. [Official] ([Gangnam Unni second statement (2026.9.8, revised 11.24)](https://unni.app/discovery/site/second-statement-260908))

## 3. Prevention Checkpoints

- **Consultation record API:** Verify on the server the ownership relationship between the requester and the consultation record being looked up. (based on inferred path)
- **Past logs:** Trace access records on the incident path back to the end of the retention period. (based on inferred path)

## References

- Asia Today, Gangnam Unni additional leak (2026.12.11): https://www.asiatoday.co.kr/kn/view.php?key=20261211010004679
- Gangnam Unni second statement (2026.9.8, revised 11.24): https://unni.app/discovery/site/second-statement-260908
- Gangnam Unni, Notice of personal data leak and apology (2026.9.7): https://unni.app/discovery/site/stray-prong-71918885
- Herald Corporation (헤럴드경제), 'Gangnam Unni' leaks personal data of 220,000 people (2026.9.7): https://www.heraldk.com/article/2026090702342465725

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
