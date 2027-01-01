# [Incident Record] Densan System (PAYSLE barcode payments; Chiba waterworks, Utsunomiya and others, Japan)

> Summary: Up to 9,435 orders and 1,016 merchants; 519 Chiba waterworks records confirmed. Weak security settings on a payment gateway server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-DENSAN-SYSTEM-PAYSLE |
| Target | Densan System (PAYSLE barcode payments; Chiba waterworks, Utsunomiya and others, Japan) |
| Category | Overseas |
| Occurred | 12.10~12.11 |
| Disclosed | 12.15 |
| Type | Supply chain |
| Damage | Up to 9,435 orders and 1,016 merchants; 519 Chiba waterworks records confirmed |
| Cause | Weak security settings on a payment gateway server |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.10–12.11: A server linking to other payment services was breached. The company disclosed it on 12.15. [Reported]
- Confirmed: 519 Chiba waterworks records (name, amount, due date), 79 Utsunomiya water users (names), and one parent paying school fees in Sakura. [Official]
- No addresses, bank accounts or card data were included. [Official]

## 2. Attack Techniques

- The company found weak security settings on the gateway server. The exact setting is undisclosed. [Reported] ([@SOHO, Chiba waterworks leak summary (2026.12, citing the company)](https://atsoho.com/blog/chiba-suido-densan-payment-data-breach))
- Where we looked: Chiba, Utsunomiya and Sakura notices, @SOHO. The company notice was not read.

## 3. Prevention Checkpoints

- **Gateway servers:** Scan monthly from outside for open admin ports and default settings.
- **Municipal payments:** Send payment vendors a bill number instead of names.

## References

- Chiba Prefecture, unauthorized access to the barcode payment service (2026.12.22): https://www.pref.chiba.lg.jp/suidou/gyoumu/press/2026/rouei1222.html
- Utsunomiya City, leak in water bill payments (2026.12.23): https://www.city.utsunomiya.lg.jp/josuido/user/ryokin/1050472.html
- Sakura City, unauthorized access at the Gakko Mall payment vendor (2026.12): https://www.city.sakura.lg.jp/soshiki/gakumuka/oshirase/23259.html
- @SOHO, Chiba waterworks leak summary (2026.12, citing the company): https://atsoho.com/blog/chiba-suido-densan-payment-data-breach

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
