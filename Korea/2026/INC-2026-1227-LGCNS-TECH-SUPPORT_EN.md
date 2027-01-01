# [Incident Record] LG CNS (technical support inquiry system)

> Summary: Employee IDs and names of support users of six services leaked or possibly leaked; scale undisclosed. Unauthorized access to the inquiry system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1227-LGCNS-TECH-SUPPORT |
| Target | LG CNS (technical support inquiry system) |
| Category | Domestic |
| Occurred | 12.19 (confirmed) |
| Disclosed | 12.27 |
| Type | Unauthorized access |
| Damage | Employee IDs and names of support users of six services leaked or possibly leaked; scale undisclosed |
| Cause | Unauthorized access to the inquiry system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- About 12.19: Signs of unauthorized external access were found in the technical support inquiry system. [Official]
- It covers support for FACTOVA, DevOn, LifeCare, EAP, DAP-MLDL and ChatGPT Enterprise. [Official]
- No breach of OpenAI systems or leak of AI chats has been confirmed. [Reported]
- The notice has no posting date. The disclosure date is the earliest day it was seen (12.27). [Inferred]
- A link to the HR support case found the same day (INC-2026-1227-LGCNS-GCSS-TWOSOME) is unconfirmed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([LG CNS, personal data leak notice (2026.12, checked 12.27)](https://www.lgcns.com/kr/notice/privacy-notice))
- Where we looked: LG CNS notice, Daily Secu.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check admin access paths and attachment views in the inquiry system first.
- **Client companies:** If tickets held credentials or network diagrams, change those passwords and keys.

## References

- LG CNS, personal data leak notice (2026.12, checked 12.27): https://www.lgcns.com/kr/notice/privacy-notice
- Daily Secu, LG CNS support system hacked (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210533

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
