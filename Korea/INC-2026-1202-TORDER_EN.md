# [Incident Record] T'order (티오더)

> Summary: Undisclosed, including store owner account passwords. External intrusion; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-TORDER |
| Target | T'order |
| Category | Domestic |
| Occurred | 11.29 |
| Disclosed | 12.2 |
| Type | Unauthorized access |
| Damage | Undisclosed, including store owner account passwords |
| Cause | External intrusion; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- In Section 3.8 of the report, this is grouped under the item 'Prosecution Service (공소청), Great Books (그레이트북스), T'order'. All three disclosed only external unauthorized access and did not reveal the path [Official]. For T'order, the leaked items include store owners' store account IDs and passwords, so owners who use the same password on other services face a risk of further damage [Inferred].

## 2. Attack Techniques

- On November 29, some systems were accessed illegally and information was viewed and exfiltrated; the company became aware the same day. [Reported] ([Boannews (보안뉴스), T'order hacked (2026.12.2)](https://www.boannews.com/news/articleView.html?idxno=147722))
- The company blocked the intrusion path and replaced admin account passwords and authentication credentials. [Official] ([Boannews, T'order hacked (2026.12.2)](https://www.boannews.com/news/articleView.html?idxno=147722))
- The system where the incident occurred was shut down. [Official] ([Boannews, T'order hacked (2026.12.2)](https://www.boannews.com/news/articleView.html?idxno=147722))
- The notice does not say whether store owner passwords were stored encrypted. [Reported] ([Boannews, T'order hacked (2026.12.2)](https://www.boannews.com/news/articleView.html?idxno=147722))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths and admin accounts of the store owner management system.
- **Store owner passwords:** Store store owner account passwords only as one-way hashes.

## References

- Boannews, T'order hacked (2026.12.2): https://www.boannews.com/media/view.asp?idx=147722
- Boannews, T'order hacked (2026.12.2): https://www.boannews.com/news/articleView.html?idxno=147722

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
