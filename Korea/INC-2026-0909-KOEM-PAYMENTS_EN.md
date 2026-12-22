# [Incident Record] Koem Payments (코엠페이먼츠) (PG payment system)

> Summary: Possible leak of payment data such as card numbers and expiry dates; scale unconfirmed. Hack of the company's own payment system; theft of payment request messages inferred.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0909-KOEM-PAYMENTS |
| Target | Koem Payments (PG payment system) |
| Category | Domestic |
| Occurred | 8.30 |
| Disclosed | 9.9 |
| Type | System hack |
| Damage | Possible leak of payment data such as card numbers and expiry dates; scale unconfirmed |
| Cause | Hack of the company's own payment system; theft of payment request messages inferred |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 8.30: The company reportedly announced that the breach occurred between 8.30 08:13 and 9.1 05:34 and that it became aware on the morning of 9.2. [Reported]
- 9.9: The Financial Supervisory Service (FSS) converted its on-site inspection of Koem Payments, together with Toss Payments, into a formal examination. Given the structure of payment request messages, it was suggested that card numbers and expiry dates, and for some payment methods even dates of birth and the first 2 digits of card PINs, may have been stolen. [Reported]
- 9.9: The company said it could not identify the affected parties because it does not hold the transaction history and card data the attacker took. [Reported]
- 10.7: It was reported that the FSS examination confirmed vulnerability attacks using Chinese IPs and AI, and that the attacker, calling themselves a "white hacker", demanded a bounty from KISA. [Reported]

## 2. Attack Techniques

- It was suggested that Koem Payments' own system was hacked and card data in payment request messages was stolen. [Reported] ([Electronic Times (전자신문), FSS begins on-site examination of Koem and Toss Payments… personal data leak (2026.9.9)](https://m.etnews.com/20260909000283))
- Financial authorities said the access IPs were presumed to be Chinese but this was hard to confirm because of possible proxying. [Reported] ([Digital Times (디지털타임스), "Concern over card PIN exposure"… FSS begins examination of PG firms Koem and Toss Pay (2026.9.9)](https://www.dt.co.kr/article/12083001))
- The FSS examination found that the attacker used AI to target system vulnerabilities and, calling themselves a white hacker, demanded a bounty from KISA. [Reported] ([News1 (뉴스1), PG data leak also a 'China-origin AI hack'… attacker claims to be a "white hacker" and demands bounty (2026.10.7)](https://www.news1.kr/finance/general-finance/6313414))

## 3. Prevention Checkpoints

- **Payment system:** Check and patch vulnerabilities in externally exposed payment APIs and management functions. (based on inferred path)
- **Detection:** Put logs and alerts in place to catch abnormal lookups and exports of payment request messages in real time.
- **Data:** Eliminate segments where card numbers, expiry dates and partial PINs flow in plaintext, to reduce damage if stolen.

## References

- Digital Times, "Concern over card PIN exposure"… FSS begins examination of PG firms Koem and Toss Pay (2026.9.9): https://www.dt.co.kr/article/12083001
- Electronic Times, FSS begins on-site examination of Koem and Toss Payments… personal data leak (2026.9.9): https://m.etnews.com/20260909000283
- Asia Today (아시아투데이), FSS begins on-site examination of PG firms with data leaks, including Toss and Koem Payments (2026.9.9): https://www.asiatoday.co.kr/kn/view.php?key=20260909010003721
- News1, PG data leak also a 'China-origin AI hack'… attacker claims to be a "white hacker" and demands bounty (2026.10.7): https://www.news1.kr/finance/general-finance/6313414

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
