# [Incident Record] Cyber Records (hometown tax contractor; Kumamoto Prefecture, Otofuke and 20 municipalities, Japan)

> Summary: Possible leaks: Otofuke 79,983, Kumamoto City about 72,000, Kumamoto Prefecture 38,319 and others. Phishing takeover of an employee's work chat account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1201-CYBER-RECORDS-FURUSATO |
| Target | Cyber Records (hometown tax contractor; Kumamoto Prefecture, Otofuke and 20 municipalities, Japan) |
| Category | Overseas |
| Occurred | 11.17~11.18 |
| Disclosed | 12.1 |
| Type | Supply chain (account takeover) |
| Damage | Possible leaks: Otofuke 79,983, Kumamoto City about 72,000, Kumamoto Prefecture 38,319 and others |
| Cause | Phishing takeover of an employee's work chat account |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 11.17 about 17:19 to 11.18 about 12:36: Chats and attachments of an employee account were open for about 19 hours. [Official]
- Donors' names, addresses, phones, emails and birth dates are in scope. No My Numbers or card numbers. [Official]
- Togitsu reported 48,838 and Minamata 22,177. Twenty municipalities are listed; counting methods differ, so the figures cannot be added. [Reported]
- An outside investigation found no dark web leak or misuse. [Official]
- Ehime Prefecture (12.28): 11,311 donors’ names and 12,653 donation records were exposed, with 117 addresses. [Official]

## 2. Attack Techniques

- An employee followed a link in a message posing as a business contact and typed login details into a fake page. The attacker could then read the chats. [Official] ([Minamata City, unauthorized access at the hometown tax contractor (2026.12.25)](https://www.city.minamata.lg.jp/kiji0035015/index.html))
- The tool was Chatwork, which warned of fake login pages twice in November. [Reported] ([issoh, leak counts by municipality (2026.12.27)](https://www.issoh.co.jp/tech/details/20746/))
- Where we looked: Cyber Records, Kumamoto, Minamata and Otofuke notices, issoh.

## 3. Prevention Checkpoints

- **Work chat:** Use phishing-resistant login such as passkeys and have admins approve new devices.
- **Sharing lists:** Do not send donor lists as chat attachments; use shared folders that expire.

## References

- Cyber Records, external investigation results (2026.12.11): https://www.cyber-records.co.jp/news/announcement20261211/
- Minamata City, unauthorized access at the hometown tax contractor (2026.12.25): https://www.city.minamata.lg.jp/kiji0035015/index.html
- Otofuke Town, unauthorized access at the hometown tax contractor (2026.12): https://www.town.otofuke.hokkaido.jp/kurashi/zei/furusatonozei/unauthorized_access.html
- Kumamoto Prefecture, unauthorized access at the hometown tax contractor (2026.12.2): https://www.pref.kumamoto.jp/soshiki/16/285751.html
- issoh, leak counts by municipality (2026.12.27): https://www.issoh.co.jp/tech/details/20746/
- Ehime Prefecture, unauthorized access to contractor’s Chatwork account (2026.12.28): https://www.pref.ehime.jp/page/166086.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
