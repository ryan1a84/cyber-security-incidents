# [Incident Record] HYUN Law (법무법인(유한) 현) (business email)

> Summary: Possible leak of email addresses, sender/recipient data, subjects, etc.; scale undisclosed. Abnormal access to business email accounts; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1005-HYUN-LAW |
| Target | HYUN Law (business email) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.5 |
| Type | Unauthorized email account access |
| Damage | Possible leak of email addresses, sender/recipient data, subjects, etc.; scale undisclosed |
| Cause | Abnormal access to business email accounts; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.24: An 'Email Database Leaked' post naming HYUN Law's domain appeared on a dark web forum; the author claimed to have exfiltrated a 247GB email DB. [Claimed]
- 10.5: In a notice on its website, HYUN Law said it had confirmed abnormal external access to some business email accounts and signs of external exposure of email-related information. Items possibly leaked: email addresses, sender/recipient information, email subjects and work-related information. [Reported]
- 10.5: The firm said whether and to what extent email bodies and attachments were actually leaked was under investigation, and that it had reported to KISA and others, blocked external access and preserved evidence. [Reported]

## 2. Attack Techniques

- The firm only described 'abnormal external access to business email accounts'; the intrusion path was not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] HYUN Law email DB leaked, dark web post appears… attacker claims "247GB leaked" (2026.10.5)](https://www.dailysecu.com/news/articleView.html?idxno=208733))
- The dark web poster claimed a 247GB email DB leak, but the scale, timing and path have not been verified. [Claimed] ([Dailysecu, [Exclusive] HYUN Law email DB leaked, dark web post appears… attacker claims "247GB leaked" (2026.10.5)](https://www.dailysecu.com/news/articleView.html?idxno=208733))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu original article; no company notice or regulator links in the article body

## 3. Prevention Checkpoints

- **Cause undisclosed:** Enforce two-step verification on all business email accounts, and block logins from overseas/new IPs and access via legacy protocols such as IMAP/POP.
- **Cause undisclosed:** Set detection rules on bulk mailbox downloads and forwarding-rule creation events, to catch exfiltration after account takeover early.

## References

- Dailysecu, [Exclusive] HYUN Law email DB leaked, dark web post appears… attacker claims "247GB leaked" (2026.10.5): https://www.dailysecu.com/news/articleView.html?idxno=208733

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
