# [Incident Record] LYNK (링크) (LYNK POS solution)

> Summary: Some merchant information and store PINs, some store members' payment history. Unauthorized access to internal systems exploiting a system vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1209-LYNK-POS |
| Target | LYNK (LYNK POS solution) |
| Category | Domestic |
| Occurred | 12.5 |
| Disclosed | 12.9 |
| Type | Vulnerability exploitation |
| Damage | Some merchant information and store PINs, some store members' payment history |
| Cause | Unauthorized access to internal systems exploiting a system vulnerability |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.5: From 12.5 to 6, the attacker exploited a system vulnerability to access internal systems without authorization, and the company confirmed the breach on 12.6. [Reported]
- 12.9: It advised that merchants' names, contact details, store names, business registration numbers, addresses and some store operating passwords (PINs), and some store members' names, mobile phone numbers, points, visit history and payment history were leaked. It said resident registration numbers, full card numbers and account numbers were not leaked. [Reported]
- 12.9: After blocking the attack path and remediating the vulnerability, it reported to the PIPC and KISA and asked merchants to change store passwords. The number of affected merchants and members was not disclosed. [Reported]

## 2. Attack Techniques

- The attacker exploited a system vulnerability to access internal systems without authorization; the specific vulnerability and attacker have not been disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] POS solution firm LYNK hacked, leaking everything from store passwords to customer payment history (2026.12.9)](https://www.dailysecu.com/news/articleView.html?idxno=210096))

## 3. Prevention Checkpoints

- **POS service operator:** Review externally exposed management/integration APIs for vulnerabilities, and store credentials such as merchant PINs as hashes, not plaintext. (based on inferred path)
- **Security monitoring:** Detect bulk queries of merchant/member data and abnormal access to internal systems in real time.
- **Merchant support:** Reset all leaked store PINs, and require additional verification when points are used to prevent misuse.

## References

- Dailysecu, [Exclusive] POS solution firm LYNK hacked, leaking everything from store passwords to customer payment history (2026.12.9): https://www.dailysecu.com/news/articleView.html?idxno=210096

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
