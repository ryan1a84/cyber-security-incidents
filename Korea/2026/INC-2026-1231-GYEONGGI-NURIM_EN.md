# [Incident Record] Gyeonggi Nurim Center (누림센터) (disability income app, via contractor)

> Summary: Participants: disability type, health records, account numbers, bankbook copies, counseling notes; scale undisclosed. Some files in the contractor's cloud were reachable from outside.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-GYEONGGI-NURIM |
| Target | Gyeonggi Nurim Center (누림센터) (disability income app, via contractor) |
| Category | Domestic |
| Occurred | 12.19 |
| Disclosed | 12.31 |
| Type | Supply chain (vendor) |
| Damage | Participants: disability type, health records, account numbers, bankbook copies, counseling notes; scale undisclosed |
| Cause | Some files in the contractor's cloud were reachable from outside |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.19–12.20 and 12.27: There was abnormal outside access. [Official]
- 12.28: A security check found records of an outsider viewing member data. Access was blocked by 12.29. [Official]
- The leak was confirmed about 19:00 on 12.30 and people were texted on 12.31. [Reported]
- Resident numbers were not collected, so not leaked. Photos, attachments and encrypted passwords are being checked. [Official]

## 2. Attack Techniques

- Some service files were reachable from outside. Whether this is linked to the NAVER Cloud breach (INC-2026-1225-NAVER-CLOUD-GOV-NKS) is being checked. [Official] ([Nurim Center, disability income data leak notice (2026.12.31)](https://www.ggnurim.or.kr/main/cop/bbs/selectBoardArticle.do?bbsId=Notice_main&nttId=83786&menuNo=030000&subMenuNo=030100))
- The account or flaw used is undisclosed. [Reported] ([Naeoe Economic TV, Gyeonggi disability income data leak (2026.12.31)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030069))
- Where we looked: Nurim Center notice, Naeoe Economic TV.

## 3. Prevention Checkpoints

- **Contractor storage:** Check public settings and access keys of storage holding bankbooks and counseling notes first. (based on inferred path)
- **Sensitive data:** Encrypt disability and health records separately from the app database.

## References

- Nurim Center, disability income data leak notice (2026.12.31): https://www.ggnurim.or.kr/main/cop/bbs/selectBoardArticle.do?bbsId=Notice_main&nttId=83786&menuNo=030000&subMenuNo=030100
- Naeoe Economic TV, Gyeonggi disability income data leak (2026.12.31): https://www.nbntv.co.kr/news/articleView.html?idxno=4030069

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
