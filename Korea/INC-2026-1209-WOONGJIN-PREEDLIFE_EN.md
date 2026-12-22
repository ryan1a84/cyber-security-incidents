# [Incident Record] Woongjin Preedlife (웅진프리드라이프) (information system)

> Summary: Whether data leaked and the scope are under investigation. Abnormal external access to the information system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1209-WOONGJIN-PREEDLIFE |
| Target | Woongjin Preedlife (information system) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.9 |
| Type | Unauthorized external access |
| Damage | Whether data leaked and the scope are under investigation |
| Cause | Abnormal external access to the information system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.9: The company posted a notice on its website that it had recently found signs of abnormal external access to its information system. [Official]
- 12.9: It said it took immediate security measures, reported to the Korea Internet & Security Agency (KISA) and the Personal Information Protection Commission (PIPC), and was working with a specialist firm to establish what happened and whether and how much data leaked. [Reported]

## 2. Attack Techniques

- Beyond the confirmed signs of abnormal external access to the information system, the intrusion path was not disclosed. [Reported] ([Yonhap News (연합뉴스) (republished by Korean Center (한민족센터)), Woongjin Thinkbig confirms additional personal data leak… this time member names, grades, etc. (2026.12.9)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1451804))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Yonhap News (republished by Korean Center)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Since the path is undisclosed, reviewing accounts, privileges and access logs of externally accessible systems comes first.
- **Reducing damage:** Because the timing overlaps with the incident at group affiliate Woongjin Thinkbig (웅진씽크빅), it is worth checking for shared accounts or infrastructure. (based on inferred path)

## References

- Yonhap News (republished by Korean Center), Woongjin Thinkbig confirms additional personal data leak… this time member names, grades, etc. (2026.12.9): https://www.koreancenter.or.kr/news/articleView.html?idxno=1451804

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
