# [Incident Record] Woowa Brothers (우아한형제들) (Baemin (배달의민족))

> Summary: About 1,000 customer records viewed without authorization, abused for revenge-for-hire. A member of a revenge-for-hire ring got hired under false pretenses as a call center agent at an outsourced processor and ran non-work lookups.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0327-BAEMIN |
| Target | Woowa Brothers (Baemin) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 3.27 |
| Type | Insider (disguised employment at outsourced processor) |
| Damage | About 1,000 customer records viewed without authorization, abused for revenge-for-hire |
| Cause | A member of a revenge-for-hire ring got hired under false pretenses as a call center agent at an outsourced processor and ran non-work lookups |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- A member of a revenge-for-hire ring got hired under false pretenses as a call center agent at an outsourced processor and ran non-work lookups
- A gang taking requests via Telegram carried out revenge-for-hire such as throwing filth from January; 4 arrested [Reported]
- 3.30 Woowa Brothers apology; reported to PIPC and began terminating the outsourced processor contract [Official]
- Full review of access history of all outsourced processor staff; tightened hiring criteria for agents [Official]

### Downstream/chain impact and follow-up notices

- 10.1: The Personal Information Protection Commission (PIPC) confirmed that the revenge-for-hire ring member, hired under false pretenses as an outsourced agent, looked up data of 467 users unrelated to work and leaked one person's data externally, and issued an improvement recommendation to Woowa Brothers (differs from the initial report of about 1,000 records). [Reported]

## 2. Attack Techniques

- Police believe one disguised agent in their 40s viewed over 1,000 personal data records without authorization. [Reported] ([Economist (이코노미스트), Personal data siphoned via disguised employment; Baemin strengthens internal controls (2026.4.2)](https://economist.co.kr/article/view/ecn202604020046))
- Revenge requests came via social media etc., and they committed acts such as throwing filth and lacquer graffiti. [Reported] ([Economist, Personal data siphoned via disguised employment; Baemin strengthens internal controls (2026.4.2)](https://economist.co.kr/article/view/ecn202604020046))
- On April 2 the agent and a superior in their 30s were arrested and sent to prosecutors for violating the Information and Communications Network Act, among others. [Reported] ([Economist, Personal data siphoned via disguised employment; Baemin strengthens internal controls (2026.4.2)](https://economist.co.kr/article/view/ecn202604020046))

## 3. Prevention Checkpoints

- **Agent lookup permissions:** Restrict outsourced agents to looking up only customers of their assigned cases.
- **Agent lookup records:** Detect customer lookups unrelated to cases and spikes in lookup volume.

## References

- Asia Economy (아시아경제), Baemin apologizes for customer data misuse via disguised employment at outsourced processor (2026.3.30): https://view.asiae.co.kr/article/2026033018262110556
- Economist, Baemin outsourced agent disguised-employment customer data case (2026.4.2): https://economist.co.kr/article/view/ecn202604020046
- Money Today (머니투데이), PIPC issues 'improvement recommendation' to Woowa Brothers (2026.10.1): https://www.mt.co.kr/en/tech/2026/10/01/2026092310383876614
- sateconomy.co.kr, Baemin apologizes for personal data incident at National Assembly audit (2026.10.7): https://www.sateconomy.co.kr/news/view/1065569460129473

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
