# [Incident Record] Juno Beauty (준오뷰티) (Juno Hair official website)

> Summary: Member, order and inquiry customers' names, contacts, addresses and order history; scale undisclosed. Illegal external access to the official website; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1220-JUNO-HAIR |
| Target | Juno Beauty (준오뷰티) (Juno Hair official website) |
| Category | Domestic |
| Occurred | 12.16 |
| Disclosed | 12.20 |
| Type | Illegal external access to website |
| Damage | Member, order and inquiry customers' names, contacts, addresses, order history etc.; scale undisclosed |
| Cause | Illegal external access to the official website; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- Around 12.16: An outside party illegally accessed the Juno Hair official website and customer data leaked. [Reported]
- It said it reported to the authorities within 24 hours of finding out. The agencies were not named. [Reported]
- 12.20: Operator Juno Beauty posted a notice. Members: name, ID, mobile, phone, email, date of birth, gender, marketing consent, last login, join date. Order customers: recipient name, contact, address, order history, payment method, tracking number, recommended salon and stylist. Inquiry customers: inquiry title, content and salon. The scale was not disclosed; resident ID numbers and card data were not included, and the 'Juno App' was not affected, it said. [Reported]

## 2. Attack Techniques

- Only an “illegal access attempt” on the official website was disclosed; the intrusion method and vulnerability type are undisclosed. Measures: blocking the access path, changing passwords, separating the old server and moving to a temporary site, and fixing weaknesses. [Reported] ([iNews24, 준오헤어도 '고객 정보 유출'⋯이름·연락처·생년월일도 (2026.12.20)](https://inews24.com/view/9990102))
- Where we looked: iNews24 and SBS Biz reports. Juno Beauty's notice itself was not obtained.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the admin screens and exposed points of a website with shop and booking features. The company itself separated the old server.
- **Secondary harm:** Order and delivery data leaked, so warn customers in advance about impersonation calls citing prepayments, delivery or refunds.

## References

- iNews24 (아이뉴스24), 준오헤어도 '고객 정보 유출'⋯이름·연락처·생년월일도 (2026.12.20): https://inews24.com/view/9990102
- SBS Biz, '준오헤어 애용했는데'…이름·연락처 등 개인정보 유출 (2026.12.20): https://biz.sbs.co.kr/amp/article/20000353921

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
