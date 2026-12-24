# [Incident Record] Ministry of the Interior and Safety (행정안전부) (AI Government Lab public GitLab)

> Summary: 69 development projects taken; 14 personal records such as name and email viewed. Outside attack on a GitLab holding public development work; cause undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-MOIS-AI-LAB-GITLAB |
| Target | Ministry of the Interior and Safety (행정안전부) (AI Government Lab public GitLab) |
| Category | Domestic |
| Occurred | 10.13–10.19 |
| Disclosed | 12.18 |
| Type | Source repository breach |
| Damage | 69 development projects taken; 14 personal records such as name and email viewed |
| Cause | Outside attack on a GitLab holding public development work; cause undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 10.13–10.19: Projects were taken from the public GitLab. The National Intelligence Service alerted the ministry. [Reported]
- 12.18: It became known through press reports. The attacker IP was blocked and access limited to lab users. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Digital Daily report (2026.12.20)](https://www.ddaily.co.kr/page/view/2026121815383968574))
- Where we looked: Digital Daily report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Keep GitLab off the public internet and check its version and project visibility.
- **Keys in source:** Revoke all API keys and passwords inside the taken projects.

## References

- Digital Daily report (2026.12.20): https://www.ddaily.co.kr/page/view/2026121815383968574

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
