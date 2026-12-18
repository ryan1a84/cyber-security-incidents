# [Incident Record] Cheonryong Country Club (천룡컨트리클럽) (member system, website)

> Summary: Members' names, dates of birth, addresses, etc., including encrypted last 6 digits of resident registration numbers and passwords. Abnormal system access by an unidentified outsider (path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0730-CHEONRYONG-CC |
| Target | Cheonryong Country Club (member system, website) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 7.30 |
| Type | Unauthorized system access |
| Damage | Members' names, dates of birth, addresses, etc., including encrypted last 6 digits of resident registration numbers and passwords |
| Cause | Abnormal system access by an unidentified outsider (path undisclosed) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 7.27: Abnormal system access by an unidentified outsider and signs of member and customer data leakage were confirmed. [Official]
- 7.30: The club apologized to members and notified them of the leaked items. Plaintext items: member ID number, name, date of birth, address, company name, ID; encrypted items: password, last 6 digits of resident registration number, mobile phone, landline, fax number, email. The scale was not disclosed. [Reported]
- 7.30: It said it reported to KISA, the Personal Information Protection Commission (PIPC) and the police, blocked the website until 8.5, and would reopen from 8.6 after installing a web application firewall. [Reported]

## 2. Attack Techniques

- The company described the cause only as "abnormal system access by an unidentified outsider" and did not disclose the intrusion path. [Reported] ([Asia Today (아시아투데이), This time a golf course was hacked… Cheonryong CC apologizes for "member personal data leak" (2026.7.30)](https://www.asiatoday.co.kr/kn/view.php?key=20260730001832458))
- It cited installing a web application firewall as the measure before reopening. [Reported] ([Asia Today, This time a golf course was hacked… Cheonryong CC apologizes for "member personal data leak" (2026.7.30)](https://www.asiatoday.co.kr/kn/view.php?key=20260730001832458))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: general search for Cheonryong CC hacking; Asia Today 7.30 report

## 3. Prevention Checkpoints

- **Cause undisclosed:** Run a vulnerability assessment on the entire website and reservation system connected to the member DB; block external access to admin pages and add two-factor authentication.
- **Cause undisclosed:** Stop collecting items not needed for reservations, such as the back digits of resident registration numbers, and destroy existing data.

## References

- Asia Today, This time a golf course was hacked… Cheonryong CC apologizes for "member personal data leak" (2026.7.30): https://www.asiatoday.co.kr/kn/view.php?key=20260730001832458

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
