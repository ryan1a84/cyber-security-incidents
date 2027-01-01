# [Incident Record] SBI Neobanking System (app platform for regional banks, Japan)

> Summary: Apps of all 13 client banks stopped; names, account numbers, transfer details leaked. Flaw in app platform Volt MX; intrusion into the development admin console.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-SBI-NEOBANKING-SYSTEM |
| Target | SBI Neobanking System (app platform for regional banks, Japan) |
| Category | Overseas |
| Occurred | 12.16 detected |
| Disclosed | 12.17 |
| Type | Supply chain |
| Damage | Apps of all 13 client banks stopped; names, account numbers, transfer details leaked |
| Cause | Flaw in app platform Volt MX; intrusion into the development admin console |
| Impact Scale | Large |
| Attack Cost | High (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- SBI Neobanking System detected unauthorized access to the Volt MX development admin console on December 16 and on December 17 announced leaks of names, birth dates, emails, account numbers, transfer destinations and transaction memos. [Reported]
- Signs of intrusion in several server environments were found early on December 18, and apps for all 13 client banks were stopped around 08:00 with no restart date. [Reported]
- Yamaguchi, Momiji, Kitakyushu, Ehime and Miyazaki banks reported leaks or possible leaks. The three Yamaguchi group banks and Ehime Bank also listed authentication or access tokens. [Reported]

## 2. Attack Techniques

- The cause was a vulnerability in HCL's app platform Volt MX, identified when the flaw was disclosed on December 18. [Reported] ([Business+IT (sbbit.jp), SBI Neobanking System breach and 13 bank app shutdown (2026.12)](https://www.sbbit.jp/article/fj/189462))
- SBI had suspected a server intrusion since December 16, but SoftBank and HCL, which provide the platform, said there was none until the flaw was disclosed. [Reported] ([Business+IT (sbbit.jp), SBI Neobanking System breach and 13 bank app shutdown (2026.12)](https://www.sbbit.jp/article/fj/189462))
- Where we looked: Business+IT, ITmedia (headline).

## 3. Prevention Checkpoints

- **Fence the dev console:** Keep app development and deployment consoles off the internet and allow access only from approved locations.
- **Verify vendor claims:** Contract for raw log access so you can check for yourself when a platform vendor says there was no intrusion.
- **Separate tenants, revoke tokens:** Isolate each client bank and keep a procedure to revoke all tokens at once.

## References

- Business+IT (sbbit.jp), SBI Neobanking System breach and 13 bank app shutdown (2026.12.19): https://www.sbbit.jp/article/fj/189462
- ITmedia NEWS, all 13 banks stop apps after breach, flaw in Volt MX (2026.12.21): https://www.itmedia.co.jp/news/article/2612/21/2000004225/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
