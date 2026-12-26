# [Incident Record] Coco's Japan (restaurant takeout site, Japan)

> Summary: ~1.149 million records viewed: names, phones, some masked card numbers. Third party accessed temporary files used for system integration.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-COCOS-JAPAN-TAKEOUT |
| Target | Coco's Japan (restaurant takeout site, Japan) |
| Category | Overseas |
| Occurred | 12.17 |
| Disclosed | 12.22 |
| Type | Data leak |
| Damage | ~1.149 million records viewed: names, phones, some masked card numbers |
| Cause | Third party accessed temporary files used for system integration |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On the morning of December 17 a third party accessed temporary files that pass takeout customer data to other systems. The company briefly stopped the server and reopened the site on the 18th. [Reported]
- It covers 864,127 records of hashed emails with phone numbers and 285,278 records of kana names with phone numbers. Of the latter, 65,869 also hold emails or the first six and last two digits of card numbers. [Reported]

## 2. Attack Techniques

- The exposed point was not the main database but temporary files created during system integration. [Reported] ([Security NEXT, Possible leak from temporary files on takeout site, Coco's (2026.12)](https://www.security-next.com/194597))
- How the files were reached is not disclosed. [Reported] ([Security NEXT, Possible leak from temporary files on takeout site, Coco's (2026.12)](https://www.security-next.com/194597))
- Where we looked: Security NEXT, Business+IT.

## 3. Prevention Checkpoints

- **Integration files:** Keep integration files in storage unreachable from outside and delete them right after transfer.
- **Exposure check:** Regularly scan public web paths for backup, temporary and export files. (based on inferred path)

## References

- Security NEXT, Possible leak from temporary files on takeout site, Coco's (2026.12.25): https://www.security-next.com/194597
- Business+IT, unauthorized access to the Coco's takeout site (Japanese) (2026.12): https://www.sbbit.jp/article/cont1/189550

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
