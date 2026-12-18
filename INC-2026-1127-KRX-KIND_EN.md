# [Incident Record] Korea Exchange (한국거래소) (KIND)

> Summary: 138 people. Malware in the disclosure system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-KRX-KIND |
| Target | Korea Exchange (KIND) |
| Category | Domestic |
| Occurred | 11.27 |
| Disclosed | 11.27 |
| Type | Malware insertion |
| Damage | 138 people |
| Cause | Malware in the disclosure system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- In section 3.8 of the report, this is grouped under the 'Daishin Securities, Samsung Securities, Korea Exchange' entry. None of the three disclosed the vulnerability type.
- Korea Exchange: Malware was inserted into KIND [Official].

## 2. Attack Techniques

- Traces remained of the malware looking up registered users' names and phone numbers. [Reported] ([The Korea Herald (코리아헤럴드), KRX listing disclosure system hit by cyberattack (2026.11.30)](https://www.koreaherald.com/article/10954028))
- An official said there were no signs that documents or files were taken. [Reported] ([The Korea Herald, KRX listing disclosure system hit by cyberattack (2026.11.30)](https://www.koreaherald.com/article/10954028))
- KIND stores contact details of listed companies' disclosure staff. [Reported] ([The Korea Herald, KRX listing disclosure system hit by cyberattack (2026.11.30)](https://www.koreaherald.com/article/10954028))
- From November 28, financial authorities and the Financial Security Institute conducted a 3-day on-site inspection. [Reported] ([The Korea Herald, KRX listing disclosure system hit by cyberattack (2026.11.30)](https://www.koreaherald.com/article/10954028))
- After blocking the access path, the Exchange checked and patched vulnerabilities in the disclosure system. [Official] ([Byline Network (바이라인네트워크), Korea Exchange hack leaks data of 138 people (2026.11.30)](https://byline.network/2026/11/1130-4/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check the KIND server for tampered files and external access paths.
- **Contact lookups:** Alert on bulk lookups of disclosure staff contact details.

## References

- The Korea Herald, KRX listing disclosure system hit by cyberattack (2026.11.30): https://www.koreaherald.com/article/10954028
- Byline Network, Korea Exchange hack leaks data of 138 people (2026.11.30): https://byline.network/2026/11/1130-4/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
