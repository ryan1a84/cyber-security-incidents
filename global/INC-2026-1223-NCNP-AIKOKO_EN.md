# [Incident Record] National Center of Neurology and Psychiatry (AI communication training service, Japan)

> Summary: Emails and training conversations of 44 research participants possibly leaked. Unauthorized access to the front-end server; settings changed and flaw fixed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-NCNP-AIKOKO |
| Target | National Center of Neurology and Psychiatry (AI communication training service, Japan) |
| Category | Overseas |
| Occurred | 12.15 confirmed |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | Emails and training conversations of 44 research participants possibly leaked |
| Cause | Unauthorized access to the front-end server; settings changed and flaw fixed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- An AI communication training service used in the center's online mental health research (KOKOROBO) was accessed without authorization. The developer Awarefy confirmed the attack records early on December 15. [Official]
- Research IDs, emails, nicknames, company names and training conversations with their evaluations are in scope for 44 participants. No trace of theft was found, but it cannot be ruled out. [Official]
- The service was suspended and all users were logged out. No sign of intrusion was found in the main KOKOROBO system or related programs within the scope checked. [Official]

## 2. Attack Techniques

- The entry point was the server that delivers the service screens. Its settings were changed and a software vulnerability was fixed. [Official] ([NCNP, notice on possible leak from unauthorized access (2026.12)](https://www.ncnp.go.jp/info/detail.php?%40uid=4Jgy1E4sTiKj1s0g))
- The intrusion method and vulnerability type are undisclosed. [Official] ([NCNP, notice on possible leak from unauthorized access (2026.12)](https://www.ncnp.go.jp/info/detail.php?%40uid=4Jgy1E4sTiKj1s0g))
- Where we looked: NCNP notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Keep the service offline until the investigation ends and revoke all keys and sessions stored on the front-end server.
- **Separate front end from data:** Split rights so the front-end server cannot read conversation records directly. (based on inferred path)
- **Pseudonymize research data:** Keep research IDs and emails in separate stores so conversations cannot be tied to a person directly.

## References

- NCNP, notice on possible leak from unauthorized access (2026.12.23): https://www.ncnp.go.jp/info/detail.php?%40uid=4Jgy1E4sTiKj1s0g

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
