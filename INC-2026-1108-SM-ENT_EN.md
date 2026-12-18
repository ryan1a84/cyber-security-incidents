# [Incident Record] SM Entertainment (SM엔터테인먼트) (e-approval and other business systems, including affiliates)

> Summary: Resident registration numbers, bank accounts and contract details of employees and others; scale undisclosed. Unauthorized access to e-approval and other business systems, documents exfiltrated.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1108-SM-ENT |
| Target | SM Entertainment (e-approval and other business systems, including affiliates) |
| Category | Domestic |
| Occurred | 11.4 |
| Disclosed | 11.8 |
| Type | Business system intrusion |
| Damage | Resident registration numbers, bank accounts and contract details of employees and others; scale undisclosed |
| Cause | Unauthorized access to e-approval and other business systems, documents exfiltrated |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.4: An external attacker accessed business systems including the e-approval system without authorization and took some document files outside. [Official]
- 11.8: SM Entertainment, Dreammaker (드림메이커) and DearU (디어유) posted apology notices on their websites. SM and Dreammaker said names, mobile numbers, addresses, account numbers, resident registration numbers and contract details leaked; DearU said employee DB fields leaked (Asia Economy reported SM's notice as dated the 6th). [Official/Reported]
- 11.9: Asia Economy (아시아경제) reported that SM had reported to KISA and the Personal Information Protection Commission (PIPC), that no fan data leaked, and that whether artist data was included was under investigation. The number of affected people was not disclosed. [Reported]

### Downstream/chain impact and follow-up notices

- 11.8: Affiliate Dreammaker Entertainment also announced that documents leaked from e-approval and other business systems, exposing resident registration numbers, account numbers, contract details and more. [Official/Reported]
- 11.8: Bubble operator DearU also announced that a business system run by an affiliate was breached, leaking employee names, dates of birth, employee numbers, contact details, departments and more (it said Bubble user data was not affected). [Official/Reported]

## 2. Attack Techniques

- The three companies said they blocked the attack IPs and access paths and replaced the key used for the unauthorized access. [Official] ([Newsis (뉴시스), Employee personal data leaked at three SM Entertainment affiliates… even contract details stolen (2026.11.8)](https://newsis.com/view/NISX20261108_0003859296))
- DearU explained that it was hit while using a business system run by another affiliate. [Official] ([Newsis, Employee personal data leaked at three SM Entertainment affiliates… even contract details stolen (2026.11.8)](https://newsis.com/view/NISX20261108_0003859296))
- The entry path and vulnerability were not disclosed, and no link has been confirmed to the October HYBE incident, which was breached through a document preview program integrated with e-approval. [Reported] ([Asia Economy, SM Also Hacked... Major Music Agencies' E-Approval Systems Breached After HYBE (2026.11.9)](https://view.asiae.co.kr/en/article/2026110910054629043))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Newsis; Asia Economy; Herald Economy; web search (SM notice)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Since the companies said they replaced the key used for unauthorized access, revoke and reissue all integration keys and service accounts for e-approval and business systems, and put external paths into business systems behind VPN and IP restrictions.
- **Cause undisclosed:** Separate contracts and approval attachments containing resident registration numbers and accounts under their own permissions, and alert on bulk downloads of approval attachments.

## References

- Newsis, Employee personal data leaked at three SM Entertainment affiliates… even contract details stolen (2026.11.8): https://newsis.com/view/NISX20261108_0003859296
- Asia Economy, SM Also Hacked... Major Music Agencies' E-Approval Systems Breached After HYBE (2026.11.9): https://view.asiae.co.kr/en/article/2026110910054629043
- Herald Economy (헤럴드경제), Electronic approval system breached around Wednesday; DearU and Dreammaker also hit (2026.11.9): https://biz.heraldcorp.com/article/10929936

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
