# [Incident Record] Ardian (아디안) (Korean clients, French HQ CRM)

> Summary: Possible leak of Korean clients' name, title, work contacts and email correspondence. Unauthorized access to HQ CRM; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-ARDIAN-KOREA |
| Target | Ardian (아디안) (Korean clients, French HQ CRM) |
| Category | Domestic |
| Occurred | Undisclosed (noticed 12.17) |
| Disclosed | 12.22 |
| Type | Unauthorized CRM access |
| Damage | Possible leak of Korean clients' name, title, work contacts, email correspondence; scale undisclosed |
| Cause | Unauthorized third-party access to the CRM; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-23 |

## 1. Incident Overview

- 12.17 08:50 (Paris time): Private equity firm Ardian noticed unauthorized third-party access to its CRM. The first intrusion time was not disclosed. [Reported]
- It posted a Korean-language notice on its website. Korean clients' name, title, work contacts and email correspondence were affected; actual leak and scale were not confirmed. [Reported]
- 12.22: Dailysecu first reported it. The notice date could not be confirmed, so the first report date is used as the disclosure date.

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Dailysecu, 글로벌 사모펀드 운용사 아디안 해킹…한국 고객 개인정보 유출 가능성 (2026.12.22)](https://www.dailysecu.com/news/articleView.html?idxno=210442))
- Because email correspondence is involved, reports said it could be used for business email compromise (BEC) and targeted phishing. [Reported]
- Where we looked: Dailysecu report, searches on the company notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Do not keep email bodies in the CRM, and open admin access only with multi-factor authentication.
- **Recipients:** Re-check any transfer or account change request in Ardian's name via a known contact's number.

## References

- Dailysecu, 글로벌 사모펀드 운용사 아디안 해킹…한국 고객 개인정보 유출 가능성 (2026.12.22): https://www.dailysecu.com/news/articleView.html?idxno=210442

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
