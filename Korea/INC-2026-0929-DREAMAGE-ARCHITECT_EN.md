# [Incident Record] Dream Age (드림에이지) (Architect: Land of Exile)

> Summary: 137 users; IMID, game and device identifiers. Abnormal external access; target system and method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0929-DREAMAGE-ARCHITECT |
| Target | Dream Age (Architect: Land of Exile) |
| Category | Domestic Game |
| Occurred | Undisclosed |
| Disclosed | 9.29 |
| Type | - |
| Damage | 137 users; IMID, game and device identifiers |
| Cause | Abnormal external access; target system and method undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Abnormal external access; target system and method undisclosed
- Internal identifiers, game-server user IDs, etc. leaked; 137 users notified individually [Reported]
- Reported to KISA and the PIPC; security hardening measures taken [Reported]
- The company said there is no possibility of external personal identification or account takeover [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: News1 9.29 (target system, method and detection circumstances not stated); search: Dream Age Architect personal data leak cause hacking; search: Dream Age 137 users personal data leak Architect abnormal access; search: Dream Age personal data leak Architect Land of Exile server; search: Dream Age personal data leak IMID game server user ID; News Tomato 9.18 (Kakao Games 140-user case, no mention of Dream Age); ASEC dark web weekly issue list — no matching case

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths and operations accounts that reach the game server user DB.

## References

- News1 (뉴스1), [Exclusive] Dream Age's 'Architect' personal data leak… 137 users affected (2026.9.29): https://www.news1.kr/it-science/game-review/6305228

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
