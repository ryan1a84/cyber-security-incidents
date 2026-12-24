# [Incident Record] Korea Federation of Banks (전국은행연합회) (loan agent lookup system)

> Summary: About 59,000 loan agents, incl. resident registration numbers, mobiles and some supporting documents. Outside breach of the loan agent lookup system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-KFB-LOAN-AGENT |
| Target | Korea Federation of Banks (전국은행연합회) (loan agent lookup system) |
| Category | Domestic |
| Occurred | 12.21 |
| Disclosed | 12.24 |
| Type | External breach |
| Damage | About 59,000 loan agents, incl. resident registration numbers, mobiles and some supporting documents |
| Cause | Outside breach of the loan agent lookup system; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.21: The loan agent lookup system was breached from outside. [Reported]
- 12.22 about 02:31: Monitoring caught signs and the leak was confirmed. The attack IP was blocked and the PIPC and others were told. [Reported]
- 12.24: The leak was disclosed and people were notified. Name, address, registration number and contracted lender were also included. [Reported]
- No leak of ordinary consumers' data was confirmed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Dailysecu, Korea Federation of Banks hacked; 59,000 loan agents' data leaked (2026.12.24)](https://www.dailysecu.com/news/articleView.html?idxno=210473))
- Where we looked: Dailysecu, Financial News, Digital Daily. The Yonhap original did not open.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check permission checks and volume limits on public lookup screens.
- **Supporting documents:** Separate or delete IDs and papers once registration review is done.
- **Resident registration numbers:** Keep only a substitute identifier in the lookup system.

## References

- Dailysecu, Korea Federation of Banks hacked; 59,000 loan agents' data leaked (2026.12.24): https://www.dailysecu.com/news/articleView.html?idxno=210473
- Financial News, Bank federation hacked; 59,000 loan agents affected (2026.12.24): https://www.fnnews.com/news/202612241814515650

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
