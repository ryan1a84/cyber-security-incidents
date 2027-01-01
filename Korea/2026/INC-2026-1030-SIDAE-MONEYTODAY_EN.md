# [Incident Record] Donghaeng Media Sidae (동행미디어 시대) (via processor Money Today, 머니투데이)

> Summary: IDs, names and contact details of 526 former Money Week subscribers. Hacking of personal information processor Money Today.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1030-SIDAE-MONEYTODAY |
| Target | Donghaeng Media Sidae (via processor Money Today) |
| Category | Domestic |
| Occurred | 9.25 |
| Disclosed | 10.30 |
| Type | Processor hacking |
| Damage | IDs, names and contact details of 526 former Money Week subscribers |
| Cause | Hacking of personal information processor Money Today |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.25: Around 1 p.m. there was illegal external access to the system of processor Money Today; Money Today blocked the path and reported to KISA. [Official]
- 10.27: A follow-up check confirmed an additional leak of former subscribers of the weekly Money Week whose data Money Today held. [Official]
- 10.30: Donghaeng Media Sidae posted an apology on its website announcing the leak of 526 subscriber records (ID, name, phone number, email, etc.). It said current member accounts and passwords were not affected. [Official]

## 2. Attack Techniques

- When personal information processor Money Today was hacked, former Money Week subscriber data remaining there was leaked as well. The article does not describe how Money Today was breached. [Reported] ([Dailysecu (데일리시큐), Money Today hack spreads to other media outlets… Donghaeng Media Sidae leaks 526 personal records (2026.10.30)](https://www.dailysecu.com/news/articleView.html?idxno=209196))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; web search (Donghaeng Media Sidae Money Week)

## 3. Prevention Checkpoints

- **Cause undisclosed:** After a publication is transferred or outsourcing ends, destroy former subscriber data remaining at the processor and obtain a destruction certificate.
- **Cause undisclosed:** Include a notification obligation and audit rights in outsourcing contracts so that you are notified immediately when a processor is breached.

## References

- Dailysecu, Money Today hack spreads to other media outlets… Donghaeng Media Sidae leaks 526 personal records (2026.10.30): https://www.dailysecu.com/news/articleView.html?idxno=209196

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
