# [Incident Record] Bank of Maharashtra (MahaPay corporate payments, India)

> Summary: About INR 925 million in 1,113 transfers, fully returned. OTP disabled and approval roles altered (police preliminary view).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1219-BANK-OF-MAHARASHTRA-MAHAPAY |
| Target | Bank of Maharashtra (MahaPay corporate payments, India) |
| Category | Overseas |
| Occurred | 12.14-12.17 |
| Disclosed | 12.19 |
| Type | Theft of funds |
| Damage | About INR 925 million in 1,113 transfers, fully returned |
| Cause | OTP disabled and approval roles altered (police preliminary view) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The state-owned bank disclosed an incident on Dec 19. Police say about INR 925 million left the MahaPay corporate platform in 1,113 transfers on Dec 14-17. [Reported]
- Funds went to accounts at 57 banks. Victims included the cricket board BCCI and a state road programme, and the bank returned all funds. [Reported]
- The Reserve Bank of India asked the bank to explain the incident and its protections. [Reported]

## 2. Attack Techniques

- Police believe the attacker may have breached the bank network and disabled OTP checks; the exact method is unconfirmed. [Reported] ([iThome, 印度國營銀行遭駭，逾9億盧比遭非法移轉，警方調查指向OTP及交易核准機制 (2026.12)](https://www.ithome.com.tw/news/181543))
- The maker-checker roles in the payment system were allegedly altered to bypass approval by two different people. [Reported] ([iThome, 印度國營銀行遭駭，逾9億盧比遭非法移轉，警方調查指向OTP及交易核准機制 (2026.12)](https://www.ithome.com.tw/news/181543))
- Where we looked: iThome.

## 3. Prevention Checkpoints

- **Control role changes:** Require out-of-band approval and instant alerts for any change to maker-checker roles.
- **Watch OTP settings:** Halt transfers automatically when OTP checks are disabled or bypassed.
- **Detect fan-out transfers:** Hold transfers that spread quickly to many banks and confirm with the customer.

## References

- iThome, 印度國營銀行遭駭，逾9億盧比遭非法移轉，警方調查指向OTP及交易核准機制 (2026.12.22): https://www.ithome.com.tw/news/181543

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
